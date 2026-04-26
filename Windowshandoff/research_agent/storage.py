from __future__ import annotations

import os
from typing import Dict, List, Optional

from research_agent.schemas.models import FeedbackRecord, RawSignal, ResearchObservation

# --- In-memory store (fallback / test mode) ---
_observations: Dict[str, ResearchObservation] = {}
_signals: Dict[str, RawSignal] = {}
_feedbacks: Dict[str, FeedbackRecord] = {}


def clear_all() -> None:
    _observations.clear()
    _signals.clear()
    _feedbacks.clear()


# --- Observations ---

def save_observation(obs: ResearchObservation) -> None:
    if _postgres_enabled():
        _pg_upsert_observation(obs)
    else:
        _observations[obs.observation_id] = obs


def get_observation(observation_id: str) -> Optional[ResearchObservation]:
    if _postgres_enabled():
        return _pg_get_observation(observation_id)
    return _observations.get(observation_id)


def get_observations_by_ticker(ticker: str) -> List[ResearchObservation]:
    if _postgres_enabled():
        return _pg_get_observations_by_ticker(ticker)
    return [o for o in _observations.values() if o.ticker == ticker]


def list_all_observations() -> List[ResearchObservation]:
    if _postgres_enabled():
        return _pg_list_all_observations()
    return list(_observations.values())


# --- Signals ---

def save_signal(signal: RawSignal) -> None:
    if _postgres_enabled():
        _pg_upsert_signal(signal)
    else:
        _signals[signal.signal_id] = signal


def get_signal(signal_id: str) -> Optional[RawSignal]:
    if _postgres_enabled():
        return _pg_get_signal(signal_id)
    return _signals.get(signal_id)


# --- Feedbacks ---

def save_feedback(feedback: FeedbackRecord) -> None:
    if _postgres_enabled():
        _pg_upsert_feedback(feedback)
    else:
        _feedbacks[feedback.feedback_id] = feedback


def list_feedbacks_for_observation(observation_id: str) -> List[FeedbackRecord]:
    if _postgres_enabled():
        return _pg_list_feedbacks(observation_id)
    return [f for f in _feedbacks.values() if f.observation_id == observation_id]


# --- Health check ---

def storage_healthcheck() -> str:
    if _postgres_enabled():
        try:
            conn = _get_pg_conn()
            conn.close()
            return "ok:postgres"
        except Exception as e:
            return f"error:postgres:{e}"
    return "ok:memory"


# --- Postgres helpers ---

def _postgres_enabled() -> bool:
    return bool(os.environ.get("RA_POSTGRES_DSN"))


def _get_pg_conn():
    import psycopg2  # type: ignore
    dsn = os.environ["RA_POSTGRES_DSN"]
    return psycopg2.connect(dsn)


def _pg_upsert_observation(obs: ResearchObservation) -> None:
    conn = _get_pg_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO ra_observations (observation_id, ticker, theme, status, payload)
                VALUES (%s, %s, %s, %s, %s::jsonb)
                ON CONFLICT (observation_id) DO UPDATE
                  SET status = EXCLUDED.status,
                      payload = EXCLUDED.payload
                """,
                (obs.observation_id, obs.ticker, obs.theme, obs.status, obs.model_dump_json()),
            )
        conn.commit()
    finally:
        conn.close()


def _pg_get_observation(observation_id: str) -> Optional[ResearchObservation]:
    conn = _get_pg_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT payload FROM ra_observations WHERE observation_id = %s",
                (observation_id,),
            )
            row = cur.fetchone()
            if row:
                return ResearchObservation.model_validate_json(row[0])
            return None
    finally:
        conn.close()


def _pg_get_observations_by_ticker(ticker: str) -> List[ResearchObservation]:
    conn = _get_pg_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT payload FROM ra_observations WHERE ticker = %s",
                (ticker,),
            )
            return [ResearchObservation.model_validate_json(row[0]) for row in cur.fetchall()]
    finally:
        conn.close()


def _pg_list_all_observations() -> List[ResearchObservation]:
    conn = _get_pg_conn()
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT payload FROM ra_observations")
            return [ResearchObservation.model_validate_json(row[0]) for row in cur.fetchall()]
    finally:
        conn.close()


def _pg_upsert_signal(signal: RawSignal) -> None:
    conn = _get_pg_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO ra_raw_signals (signal_id, ticker, event_type, payload)
                VALUES (%s, %s, %s, %s::jsonb)
                ON CONFLICT (signal_id) DO NOTHING
                """,
                (signal.signal_id, signal.ticker, signal.event_type, signal.model_dump_json()),
            )
        conn.commit()
    finally:
        conn.close()


def _pg_get_signal(signal_id: str) -> Optional[RawSignal]:
    conn = _get_pg_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT payload FROM ra_raw_signals WHERE signal_id = %s",
                (signal_id,),
            )
            row = cur.fetchone()
            if row:
                return RawSignal.model_validate_json(row[0])
            return None
    finally:
        conn.close()


def _pg_upsert_feedback(feedback: FeedbackRecord) -> None:
    conn = _get_pg_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                """
                INSERT INTO ra_feedbacks (feedback_id, observation_id, label, payload)
                VALUES (%s, %s, %s, %s::jsonb)
                ON CONFLICT (feedback_id) DO NOTHING
                """,
                (
                    feedback.feedback_id,
                    feedback.observation_id,
                    feedback.label,
                    feedback.model_dump_json(),
                ),
            )
        conn.commit()
    finally:
        conn.close()


def _pg_list_feedbacks(observation_id: str) -> List[FeedbackRecord]:
    conn = _get_pg_conn()
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT payload FROM ra_feedbacks WHERE observation_id = %s",
                (observation_id,),
            )
            return [FeedbackRecord.model_validate_json(row[0]) for row in cur.fetchall()]
    finally:
        conn.close()
