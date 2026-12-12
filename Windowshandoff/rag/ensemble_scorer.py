"""
Ensemble Scoring Module (Phase 3)

Late-fusion ensemble re-scoring using a cross-encoder model.
Runs secondary model over candidate documents returned by primary search,
then fuses primary and secondary scores via weighted sum.

Design rationale:
- NOT vector concatenation (would break vector(1024) column type)
- NOT weighted average (mathematically invalid across different model spaces)
- Late fusion: secondary model scores top-k candidates at retrieval time
- Cross-encoder runs on candidate set only (~20 docs), not full corpus

Feature flag: ENABLE_ENSEMBLE_SCORING (default: false)
Optional dependency: sentence-transformers
"""
from __future__ import annotations

import logging
import os
from dataclasses import dataclass, field
from typing import List, Optional, Tuple

from langchain_core.documents import Document

logger = logging.getLogger(__name__)


@dataclass
class EnsembleConfig:
    """Configuration for ensemble scoring."""
    enabled: bool = False
    secondary_model_name: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"
    secondary_model_path: Optional[str] = None
    fusion_weight_primary: float = 0.7
    fusion_weight_secondary: float = 0.3
    max_input_length: int = 512

    @classmethod
    def from_env(cls) -> "EnsembleConfig":
        enabled = os.getenv(
            "ENABLE_ENSEMBLE_SCORING", ""
        ).lower() in ("1", "true", "yes")
        model_path = os.getenv("ENSEMBLE_MODEL_PATH", "").strip() or None
        return cls(
            enabled=enabled,
            secondary_model_name=(
                model_path
                if model_path
                else os.getenv(
                    "ENSEMBLE_MODEL",
                    "cross-encoder/ms-marco-MiniLM-L-6-v2",
                )
            ),
            secondary_model_path=model_path,
            fusion_weight_primary=float(
                os.getenv("ENSEMBLE_WEIGHT_PRIMARY", "0.7")
            ),
            fusion_weight_secondary=float(
                os.getenv("ENSEMBLE_WEIGHT_SECONDARY", "0.3")
            ),
        )


class EnsembleScorer:
    """
    Late-fusion ensemble scorer.

    Takes primary search results with scores, re-scores with a cross-encoder
    model, and returns fused ranking.

    Usage:
        scorer = EnsembleScorer(EnsembleConfig(enabled=True))
        reranked = scorer.rescore(query, docs_with_scores)
    """

    def __init__(self, config: Optional[EnsembleConfig] = None):
        self.config = config or EnsembleConfig.from_env()
        self._cross_encoder = None
        if self.config.enabled:
            self._init_cross_encoder()

    def _init_cross_encoder(self):
        """Initialize cross-encoder model. Graceful degradation if unavailable."""
        try:
            from sentence_transformers import CrossEncoder

            self._cross_encoder = CrossEncoder(
                self.config.secondary_model_name,
                max_length=self.config.max_input_length,
            )
            if self.config.secondary_model_path:
                logger.info(
                    "Ensemble CrossEncoder loaded from path: "
                    f"{self.config.secondary_model_path}"
                )
            logger.info(
                f"Ensemble CrossEncoder loaded: "
                f"{self.config.secondary_model_name}"
            )
        except ImportError:
            logger.warning(
                "sentence-transformers not installed. "
                "Install with: pip install sentence-transformers. "
                "Ensemble scoring disabled."
            )
            self.config.enabled = False
        except Exception as e:
            logger.warning(f"CrossEncoder init failed: {e}. Ensemble disabled.")
            self.config.enabled = False

    def rescore(
        self,
        query: str,
        docs_with_scores: List[Tuple[Document, float]],
    ) -> List[Tuple[Document, float]]:
        """
        Re-score documents using ensemble fusion.

        Args:
            query: The user query
            docs_with_scores: [(Document, primary_score), ...]

        Returns:
            Re-ranked [(Document, fused_score), ...] in descending order
        """
        if (
            not self.config.enabled
            or not self._cross_encoder
            or not docs_with_scores
        ):
            return docs_with_scores

        # Compute secondary scores via cross-encoder
        pairs = [
            (query, doc.page_content[: self.config.max_input_length])
            for doc, _ in docs_with_scores
        ]
        try:
            secondary_scores = self._cross_encoder.predict(pairs)
        except Exception as e:
            logger.warning(f"Ensemble scoring failed: {e}")
            return docs_with_scores

        # Normalize scores to [0, 1]
        norm_primary = _min_max_normalize(
            [s for _, s in docs_with_scores]
        )
        norm_secondary = _min_max_normalize(list(secondary_scores))

        # Fuse
        w1 = self.config.fusion_weight_primary
        w2 = self.config.fusion_weight_secondary
        fused = []
        for i, (doc, _) in enumerate(docs_with_scores):
            fused_score = w1 * norm_primary[i] + w2 * norm_secondary[i]
            doc.metadata["ensemble_primary_score"] = round(norm_primary[i], 4)
            doc.metadata["ensemble_secondary_score"] = round(
                norm_secondary[i], 4
            )
            doc.metadata["ensemble_fused_score"] = round(fused_score, 4)
            fused.append((doc, fused_score))

        fused.sort(key=lambda x: x[1], reverse=True)
        return fused


def _min_max_normalize(scores: List[float]) -> List[float]:
    """Normalize scores to [0, 1] via min-max scaling."""
    if not scores:
        return scores
    min_s = min(scores)
    max_s = max(scores)
    range_s = max_s - min_s
    if range_s == 0:
        return [0.5] * len(scores)
    return [(s - min_s) / range_s for s in scores]
