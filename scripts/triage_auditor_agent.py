#!/usr/bin/env python3
"""
Triage Auditor Agent v1.0
投研分诊审计 Agent

功能：
1. 分层抽样：从 PASS/TRASH/FAILED 三个来源抽样
2. DeepSeek 智能评估：调用 LLM 进行定性评估
3. 打分矩阵：FN/FP/Logic_Inconsistency 评估
4. 输出审计报告与黑名单优化建议
"""

import os
import re
import json
import random
import hashlib
from datetime import datetime
from pathlib import Path
from typing import Optional, List, Dict, Tuple, Any
from dataclasses import dataclass, field, asdict
from collections import Counter
import yaml

try:
    from openai import OpenAI
except ImportError:
    print("请安装 openai: pip install openai")
    exit(1)


# ============================================================================
# 路径配置
# ============================================================================
BASE_DOC_PATH = Path("/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents")
CLEANED_INPUT_DIR = BASE_DOC_PATH / "cleaned_input"
WECHAT_INPUT_DIR = BASE_DOC_PATH / "微信公众号md"
MAINTENANCE_DIR = WECHAT_INPUT_DIR / "维护清单"
TRASH_BIN = MAINTENANCE_DIR / "trash_bin"
FAILED_SCRAPES_LOG = MAINTENANCE_DIR / "failed_scrapes.md"

# 输出目录
OUTPUT_DIR = MAINTENANCE_DIR

# ============================================================================
# 抽样配置
# ============================================================================
SAMPLE_CONFIG = {
    "pass": 50,      # 从 cleaned_input (PASS) 抽样
    "trash": 10,     # 从 trash_bin (TRASH) 抽样
    "failed": 5,     # 从 failed_scrapes.md 抽样
}

# ============================================================================
# 评分权重
# ============================================================================
SCORING_WEIGHTS = {
    "FN": -10,              # False Negative: 该拦没拦
    "FP": -20,              # False Positive: 该留没留
    "Logic_Inconsistency": -5,  # 逻辑不一致: 标记为 T3 但内容是 T1
    "Correct": 0,           # 正确判定
}

# ============================================================================
# 核心评估标准（用于 Prompt）
# ============================================================================
AUDIT_CRITERIA = """
## 核心价值判定标准

### 应该 PASS（放行）的文章：
1. **M7/NV/Tesla/Google 链**: 涉及 NVIDIA、Tesla、Google、Apple、Microsoft、Amazon、Meta 及其核心供应链
2. **战略突破**: 具备冲击全球定价权的技术进步（如架构创新、先进制程突破、存储器突破）
3. **深度产业分析**: 含有具体数据支撑的深度研究报告
4. **硬核技术内容**: 涉及 CoWoS、HBM、光模块、AI 芯片等核心技术

### 应该 BLOCK（拦截）的文章：
1. **中国 LLM 营销噪音**: 无数据支持的中国 LLM 营销话术（如"遥遥领先"、"全球首发"、"吊打 GPT"）
2. **Apple 链低壁垒零件**: 手机壳、数据线、声学模组等低技术含量消费电子
3. **宏观随笔/情绪文**: 无具体数据、纯情绪输出的股市评论
4. **教程/入门指南**: API 调用教程、使用指南等非投研内容

### 应该 TRASH（废弃）的文章：
1. **抓取失败**: 文件过小、内容不完整
2. **纯营销内容**: 无实质内容的广告、推广

### 时效性分类（T1/T2/T3）标准：
- T1 (实时): 晨报、快讯、盘前盘后、财报速递
- T2 (基础): 技术原理、产业图谱、深度报告
- T3 (战略): 竞争格局、博弈分析、估值分析
"""


# ============================================================================
# 数据结构
# ============================================================================
@dataclass
class SampledDocument:
    """抽样文档"""
    file_path: Path
    source_type: str  # pass, trash, failed
    content: str = ""
    title: str = ""
    frontmatter: Dict = field(default_factory=dict)
    # 审计结果
    llm_verdict: str = ""  # 应该 PASS / 应该 BLOCK / 应该 TRASH
    llm_reasoning: str = ""
    llm_detected_type: str = ""  # T1/T2/T3
    llm_key_signals: List[str] = field(default_factory=list)
    # 评分
    score: int = 0
    error_type: str = ""  # FN, FP, Logic_Inconsistency, Correct


@dataclass
class AuditResult:
    """审计结果汇总"""
    audit_date: str
    total_sampled: int = 0
    pass_sampled: int = 0
    trash_sampled: int = 0
    failed_sampled: int = 0
    # 评分统计
    total_score: int = 0
    fn_count: int = 0  # False Negative
    fp_count: int = 0  # False Positive
    logic_inconsistency_count: int = 0
    correct_count: int = 0
    # 高频误判词
    misclassified_keywords: Dict[str, int] = field(default_factory=dict)
    # 建议黑名单
    suggested_blacklist: List[str] = field(default_factory=list)
    # 详细记录
    documents: List[SampledDocument] = field(default_factory=list)


# ============================================================================
# DeepSeek 客户端
# ============================================================================
class DeepSeekClient:
    """DeepSeek API 客户端"""

    def __init__(self):
        self.api_key = os.getenv("DEEPSEEK_API_KEY")
        self.base_url = os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1")

        if not self.api_key:
            raise ValueError("请设置 DEEPSEEK_API_KEY 环境变量")

        self.client = OpenAI(
            api_key=self.api_key,
            base_url=self.base_url
        )

    def evaluate_document(self, content: str, current_action: str,
                         current_type: str = "T2") -> Dict[str, Any]:
        """
        评估单篇文档

        Args:
            content: 文档内容（截取前3000字）
            current_action: 当前分诊结果 (pass/trash/failed)
            current_type: 当前时效性分类 (T1/T2/T3)

        Returns:
            评估结果字典
        """
        # 截取内容避免 token 过长
        truncated_content = content[:3000] if len(content) > 3000 else content

        prompt = f"""你是资深投研审计员。请评估以下文章是否符合投研价值标准。

{AUDIT_CRITERIA}

---
## 当前分诊结果
- 动作: {current_action.upper()}
- 时效性分类: {current_type}

---
## 待评估文章内容
```
{truncated_content}
```

---
## 请输出 JSON 格式评估结果

请严格按以下 JSON 格式输出，不要输出其他内容：
```json
{{
    "verdict": "应该 PASS / 应该 BLOCK / 应该 TRASH",
    "reasoning": "判定理由（50字以内）",
    "detected_type": "T1 / T2 / T3",
    "key_signals": ["信号词1", "信号词2", "信号词3"],
    "misclassification_keywords": ["可能导致误判的高频词"]
}}
```

注意：
1. verdict 必须是"应该 PASS"、"应该 BLOCK"、"应该 TRASH"三选一
2. key_signals 列出触发判定的关键信号词（最多3个）
3. misclassification_keywords 列出可能导致误判的关键词（如"收评"、"利文斯顿"、"宏观随笔"等）
"""

        try:
            response = self.client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": "你是专业的投研审计员，请严格按JSON格式输出评估结果。"},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.1,
                max_tokens=500
            )

            result_text = response.choices[0].message.content.strip()

            # 提取 JSON
            json_match = re.search(r'```json\s*(.*?)\s*```', result_text, re.DOTALL)
            if json_match:
                result_text = json_match.group(1)

            # 尝试解析 JSON
            try:
                result = json.loads(result_text)
                return result
            except json.JSONDecodeError:
                # 如果解析失败，尝试提取关键信息
                return {
                    "verdict": self._extract_verdict(result_text),
                    "reasoning": result_text[:100],
                    "detected_type": "T2",
                    "key_signals": [],
                    "misclassification_keywords": []
                }

        except Exception as e:
            print(f"[ERROR] DeepSeek API 调用失败: {e}")
            return {
                "verdict": "评估失败",
                "reasoning": str(e),
                "detected_type": "T2",
                "key_signals": [],
                "misclassification_keywords": []
            }

    def _extract_verdict(self, text: str) -> str:
        """从文本中提取判定结果"""
        if "应该 PASS" in text or "应该PASS" in text:
            return "应该 PASS"
        elif "应该 BLOCK" in text or "应该BLOCK" in text:
            return "应该 BLOCK"
        elif "应该 TRASH" in text or "应该TRASH" in text:
            return "应该 TRASH"
        return "评估失败"


# ============================================================================
# 审计 Agent
# ============================================================================
class TriageAuditorAgent:
    """投研分诊审计 Agent"""

    def __init__(self, use_llm: bool = True):
        self.use_llm = use_llm
        self.deepseek = DeepSeekClient() if use_llm else None
        self.audit_result = AuditResult(
            audit_date=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )

    def _ensure_directories(self):
        """确保必要目录存在"""
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    # =========================================================================
    # 分层抽样
    # =========================================================================
    def stratified_sampling(self) -> List[SampledDocument]:
        """分层抽样"""
        samples = []

        # 1. 从 cleaned_input (PASS) 抽样
        pass_samples = self._sample_from_pass(SAMPLE_CONFIG["pass"])
        samples.extend(pass_samples)
        print(f"[SAMPLING] PASS 样本: {len(pass_samples)}")

        # 2. 从 trash_bin (TRASH) 抽样
        trash_samples = self._sample_from_trash(SAMPLE_CONFIG["trash"])
        samples.extend(trash_samples)
        print(f"[SAMPLING] TRASH 样本: {len(trash_samples)}")

        # 3. 从 failed_scrapes.md 抽样
        failed_samples = self._sample_from_failed(SAMPLE_CONFIG["failed"])
        samples.extend(failed_samples)
        print(f"[SAMPLING] FAILED 样本: {len(failed_samples)}")

        self.audit_result.total_sampled = len(samples)
        self.audit_result.pass_sampled = len(pass_samples)
        self.audit_result.trash_sampled = len(trash_samples)
        self.audit_result.failed_sampled = len(failed_samples)

        return samples

    def _sample_from_pass(self, n: int) -> List[SampledDocument]:
        """从 PASS 目录抽样"""
        samples = []
        all_files = list(CLEANED_INPUT_DIR.glob("*.md"))

        if len(all_files) == 0:
            print(f"[WARN] PASS 目录为空: {CLEANED_INPUT_DIR}")
            return samples

        # 随机抽样
        sample_files = random.sample(all_files, min(n, len(all_files)))

        for file_path in sample_files:
            try:
                content = file_path.read_text(encoding="utf-8")
                doc = SampledDocument(
                    file_path=file_path,
                    source_type="pass",
                    content=content,
                    title=file_path.stem
                )

                # 解析 frontmatter
                doc.frontmatter = self._parse_frontmatter(content)
                samples.append(doc)
            except Exception as e:
                print(f"[ERROR] 读取文件失败: {file_path} - {e}")

        return samples

    def _sample_from_trash(self, n: int) -> List[SampledDocument]:
        """从 TRASH 目录抽样"""
        samples = []

        if not TRASH_BIN.exists():
            print(f"[WARN] TRASH 目录不存在: {TRASH_BIN}")
            return samples

        all_files = list(TRASH_BIN.glob("*.md"))

        if len(all_files) == 0:
            print(f"[WARN] TRASH 目录为空: {TRASH_BIN}")
            return samples

        # 随机抽样
        sample_files = random.sample(all_files, min(n, len(all_files)))

        for file_path in sample_files:
            try:
                content = file_path.read_text(encoding="utf-8")
                doc = SampledDocument(
                    file_path=file_path,
                    source_type="trash",
                    content=content,
                    title=file_path.stem
                )
                samples.append(doc)
            except Exception as e:
                print(f"[ERROR] 读取文件失败: {file_path} - {e}")

        return samples

    def _sample_from_failed(self, n: int) -> List[SampledDocument]:
        """从 failed_scrapes.md 抽样"""
        samples = []

        if not FAILED_SCRAPES_LOG.exists():
            print(f"[WARN] Failed scrapes 日志不存在: {FAILED_SCRAPES_LOG}")
            return samples

        try:
            content = FAILED_SCRAPES_LOG.read_text(encoding="utf-8")

            # 解析表格行
            lines = content.strip().split("\n")
            entries = []
            for line in lines:
                if line.startswith("|") and "时间" not in line and "---" not in line:
                    parts = [p.strip() for p in line.split("|") if p.strip()]
                    if len(parts) >= 3:
                        entries.append({
                            "timestamp": parts[0],
                            "filename": parts[1],
                            "reason": parts[2]
                        })

            # 随机抽样
            sample_entries = random.sample(entries, min(n, len(entries)))

            for entry in sample_entries:
                # 尝试从 trash_bin 找到对应文件
                trash_file = TRASH_BIN / entry["filename"]
                if trash_file.exists():
                    try:
                        file_content = trash_file.read_text(encoding="utf-8")
                    except:
                        file_content = f"[抓取失败] {entry['reason']}"
                else:
                    file_content = f"[抓取失败] {entry['reason']}"

                doc = SampledDocument(
                    file_path=trash_file if trash_file.exists() else Path(entry["filename"]),
                    source_type="failed",
                    content=file_content,
                    title=entry["filename"].replace(".md", "")
                )
                samples.append(doc)

        except Exception as e:
            print(f"[ERROR] 解析 failed_scrapes.md 失败: {e}")

        return samples

    def _parse_frontmatter(self, content: str) -> Dict:
        """解析 YAML frontmatter"""
        if not content.startswith("---"):
            return {}

        try:
            end_idx = content.find("---", 3)
            if end_idx == -1:
                return {}

            yaml_content = content[3:end_idx].strip()
            return yaml.safe_load(yaml_content) or {}
        except Exception:
            return {}

    # =========================================================================
    # LLM 评估
    # =========================================================================
    def evaluate_samples(self, samples: List[SampledDocument]) -> None:
        """使用 DeepSeek 评估所有样本"""
        for i, doc in enumerate(samples, 1):
            print(f"[EVAL {i}/{len(samples)}] {doc.title[:40]}...")

            if self.use_llm and self.deepseek:
                current_type = doc.frontmatter.get("research_type", "T2")
                result = self.deepseek.evaluate_document(
                    content=doc.content,
                    current_action=doc.source_type,
                    current_type=current_type
                )

                doc.llm_verdict = result.get("verdict", "评估失败")
                doc.llm_reasoning = result.get("reasoning", "")
                doc.llm_detected_type = result.get("detected_type", "T2")
                doc.llm_key_signals = result.get("key_signals", [])

                # 收集误判关键词
                misclass_keywords = result.get("misclassification_keywords", [])
                for kw in misclass_keywords:
                    if kw:
                        self.audit_result.misclassified_keywords[kw] = \
                            self.audit_result.misclassified_keywords.get(kw, 0) + 1
            else:
                # 无 LLM 模式，使用规则评估
                doc.llm_verdict = self._rule_based_evaluation(doc)
                doc.llm_reasoning = "规则评估"

            # 计算得分
            self._calculate_score(doc)

            print(f"         -> {doc.llm_verdict} (Score: {doc.score})")

    def _rule_based_evaluation(self, doc: SampledDocument) -> str:
        """基于规则的简单评估（无 LLM 时使用）"""
        content = doc.content.lower()

        # 简单规则
        if len(doc.content) < 200:
            return "应该 TRASH"

        # 高价值信号
        high_value_signals = ["nvidia", "英伟达", "h100", "hbm", "cowos", "光模块",
                             "特斯拉", "tesla", "台积电", "tsmc", "deepseek"]
        for signal in high_value_signals:
            if signal in content:
                return "应该 PASS"

        # 噪音信号
        noise_signals = ["收评", "晨报", "快讯", "股市研判", "遥遥领先", "全球首发"]
        noise_count = sum(1 for s in noise_signals if s in content)
        if noise_count >= 2:
            return "应该 BLOCK"

        return "应该 PASS"

    def _calculate_score(self, doc: SampledDocument) -> None:
        """计算文档得分"""
        verdict = doc.llm_verdict.strip()
        source = doc.source_type

        # 判定逻辑：
        # - PASS 源 + "应该 BLOCK/TRASH" = FN (该拦没拦)
        # - TRASH 源 + "应该 PASS" = FP (该留没留)
        # - 类型不一致 = Logic_Inconsistency

        if source == "pass":
            if "BLOCK" in verdict or "TRASH" in verdict:
                doc.error_type = "FN"
                doc.score = SCORING_WEIGHTS["FN"]
                self.audit_result.fn_count += 1
            else:
                # 检查类型一致性
                current_type = doc.frontmatter.get("research_type", "T2")
                if doc.llm_detected_type and doc.llm_detected_type != current_type:
                    doc.error_type = "Logic_Inconsistency"
                    doc.score = SCORING_WEIGHTS["Logic_Inconsistency"]
                    self.audit_result.logic_inconsistency_count += 1
                else:
                    doc.error_type = "Correct"
                    doc.score = SCORING_WEIGHTS["Correct"]
                    self.audit_result.correct_count += 1

        elif source == "trash":
            if "PASS" in verdict:
                doc.error_type = "FP"
                doc.score = SCORING_WEIGHTS["FP"]
                self.audit_result.fp_count += 1
            else:
                doc.error_type = "Correct"
                doc.score = SCORING_WEIGHTS["Correct"]
                self.audit_result.correct_count += 1

        elif source == "failed":
            # Failed 源一般都是正确的 TRASH
            if "PASS" in verdict:
                doc.error_type = "FP"
                doc.score = SCORING_WEIGHTS["FP"]
                self.audit_result.fp_count += 1
            else:
                doc.error_type = "Correct"
                doc.score = SCORING_WEIGHTS["Correct"]
                self.audit_result.correct_count += 1

        self.audit_result.total_score += doc.score
        self.audit_result.documents.append(doc)

    # =========================================================================
    # 生成报告
    # =========================================================================
    def generate_report(self) -> str:
        """生成审计报告 Markdown"""
        report = []
        report.append("# 投研分诊质量审计报告")
        report.append(f"\n**审计日期**: {self.audit_result.audit_date}")
        report.append(f"\n**审计模式**: {'DeepSeek LLM' if self.use_llm else '规则评估'}")

        # 统计摘要
        report.append("\n## 1. 抽样统计")
        report.append(f"\n| 指标 | 数值 |")
        report.append(f"|------|------|")
        report.append(f"| 总抽样数 | {self.audit_result.total_sampled} |")
        report.append(f"| PASS 样本 | {self.audit_result.pass_sampled} |")
        report.append(f"| TRASH 样本 | {self.audit_result.trash_sampled} |")
        report.append(f"| FAILED 样本 | {self.audit_result.failed_sampled} |")

        # 评分统计
        report.append("\n## 2. 评分统计")
        report.append(f"\n| 错误类型 | 数量 | 权重 | 小计 |")
        report.append(f"|----------|------|------|------|")
        report.append(f"| FN (该拦没拦) | {self.audit_result.fn_count} | {SCORING_WEIGHTS['FN']} | {self.audit_result.fn_count * SCORING_WEIGHTS['FN']} |")
        report.append(f"| FP (该留没留) | {self.audit_result.fp_count} | {SCORING_WEIGHTS['FP']} | {self.audit_result.fp_count * SCORING_WEIGHTS['FP']} |")
        report.append(f"| Logic_Inconsistency | {self.audit_result.logic_inconsistency_count} | {SCORING_WEIGHTS['Logic_Inconsistency']} | {self.audit_result.logic_inconsistency_count * SCORING_WEIGHTS['Logic_Inconsistency']} |")
        report.append(f"| Correct | {self.audit_result.correct_count} | {SCORING_WEIGHTS['Correct']} | 0 |")
        report.append(f"| **总分** | - | - | **{self.audit_result.total_score}** |")

        # 质量评估
        accuracy = self.audit_result.correct_count / max(1, self.audit_result.total_sampled) * 100
        report.append(f"\n**准确率**: {accuracy:.1f}%")

        if accuracy >= 90:
            report.append("\n**评估结论**: ✅ 分诊质量优秀")
        elif accuracy >= 70:
            report.append("\n**评估结论**: ⚠️ 分诊质量合格，有优化空间")
        else:
            report.append("\n**评估结论**: ❌ 分诊质量需要重点改进")

        # 高频误判词
        report.append("\n## 3. 高频误判关键词")
        if self.audit_result.misclassified_keywords:
            report.append("\n| 关键词 | 出现次数 |")
            report.append("|--------|----------|")
            sorted_keywords = sorted(
                self.audit_result.misclassified_keywords.items(),
                key=lambda x: x[1],
                reverse=True
            )[:20]
            for kw, count in sorted_keywords:
                report.append(f"| {kw} | {count} |")
        else:
            report.append("\n无高频误判关键词")

        # FN 详细列表
        report.append("\n## 4. False Negative 详情（该拦没拦）")
        fn_docs = [d for d in self.audit_result.documents if d.error_type == "FN"]
        if fn_docs:
            report.append("\n| 文件名 | 判定 | 理由 |")
            report.append("|--------|------|------|")
            for doc in fn_docs:
                title_short = doc.title[:30] + "..." if len(doc.title) > 30 else doc.title
                report.append(f"| {title_short} | {doc.llm_verdict} | {doc.llm_reasoning[:50]} |")
        else:
            report.append("\n无 False Negative 案例")

        # FP 详细列表
        report.append("\n## 5. False Positive 详情（该留没留）")
        fp_docs = [d for d in self.audit_result.documents if d.error_type == "FP"]
        if fp_docs:
            report.append("\n| 文件名 | 判定 | 理由 |")
            report.append("|--------|------|------|")
            for doc in fp_docs:
                title_short = doc.title[:30] + "..." if len(doc.title) > 30 else doc.title
                report.append(f"| {title_short} | {doc.llm_verdict} | {doc.llm_reasoning[:50]} |")
        else:
            report.append("\n无 False Positive 案例")

        # 逻辑不一致详情
        report.append("\n## 6. 逻辑不一致详情（类型分类错误）")
        logic_docs = [d for d in self.audit_result.documents if d.error_type == "Logic_Inconsistency"]
        if logic_docs:
            report.append("\n| 文件名 | 原分类 | LLM 判定 |")
            report.append("|--------|--------|----------|")
            for doc in logic_docs:
                title_short = doc.title[:30] + "..." if len(doc.title) > 30 else doc.title
                original_type = doc.frontmatter.get("research_type", "T2")
                report.append(f"| {title_short} | {original_type} | {doc.llm_detected_type} |")
        else:
            report.append("\n无逻辑不一致案例")

        # 优化建议
        report.append("\n## 7. 优化建议")
        report.append("\n### 7.1 建议加入黑名单的关键词")
        self._generate_blacklist_suggestions()
        if self.audit_result.suggested_blacklist:
            for kw in self.audit_result.suggested_blacklist:
                report.append(f"- `{kw}`")
        else:
            report.append("- 暂无建议")

        report.append("\n### 7.2 具体改进措施")
        if self.audit_result.fn_count > 0:
            report.append("- **降低漏网率**: 审查 FN 案例，增加噪音关键词黑名单")
        if self.audit_result.fp_count > 0:
            report.append("- **降低误杀率**: 审查 FP 案例，调整 TRASH 阈值或白名单")
        if self.audit_result.logic_inconsistency_count > 0:
            report.append("- **优化类型分类**: 审查时效性分类逻辑，校准 T1/T2/T3 关键词")

        return "\n".join(report)

    def _generate_blacklist_suggestions(self) -> None:
        """生成黑名单建议"""
        suggestions = []

        # 从高频误判词中提取
        if self.audit_result.misclassified_keywords:
            sorted_keywords = sorted(
                self.audit_result.misclassified_keywords.items(),
                key=lambda x: x[1],
                reverse=True
            )
            for kw, count in sorted_keywords[:10]:
                if count >= 2:
                    suggestions.append(kw)

        # 从 FN 案例中提取
        fn_docs = [d for d in self.audit_result.documents if d.error_type == "FN"]
        for doc in fn_docs:
            for signal in doc.llm_key_signals:
                if signal and signal not in suggestions:
                    suggestions.append(signal)

        self.audit_result.suggested_blacklist = suggestions[:15]

    def save_blacklist_json(self, output_path: Path) -> None:
        """保存黑名单建议 JSON"""
        data = {
            "generated_at": self.audit_result.audit_date,
            "suggested_additions": {
                "noise_signals": self.audit_result.suggested_blacklist,
                "high_frequency_misclassified": dict(
                    sorted(
                        self.audit_result.misclassified_keywords.items(),
                        key=lambda x: x[1],
                        reverse=True
                    )[:20]
                )
            },
            "fn_examples": [
                {
                    "title": d.title,
                    "key_signals": d.llm_key_signals,
                    "reasoning": d.llm_reasoning
                }
                for d in self.audit_result.documents if d.error_type == "FN"
            ],
            "fp_examples": [
                {
                    "title": d.title,
                    "reasoning": d.llm_reasoning
                }
                for d in self.audit_result.documents if d.error_type == "FP"
            ]
        }

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        print(f"[OUTPUT] 黑名单建议已保存: {output_path}")

    # =========================================================================
    # 主流程
    # =========================================================================
    def run(self, dry_run: bool = False) -> None:
        """运行审计流程"""
        print("=" * 60)
        print("Triage Auditor Agent v1.0")
        print("=" * 60)
        print(f"PASS 目录: {CLEANED_INPUT_DIR}")
        print(f"TRASH 目录: {TRASH_BIN}")
        print(f"FAILED 日志: {FAILED_SCRAPES_LOG}")
        print(f"模式: {'DRY RUN' if dry_run else 'EXECUTE'}")
        print(f"LLM: {'DeepSeek' if self.use_llm else '规则评估'}")
        print("=" * 60)

        # 1. 分层抽样
        print("\n[STEP 1] 分层抽样...")
        samples = self.stratified_sampling()

        if not samples:
            print("[ERROR] 无法获取样本，审计终止")
            return

        # 2. LLM 评估
        print(f"\n[STEP 2] 评估 {len(samples)} 个样本...")
        self.evaluate_samples(samples)

        # 3. 生成报告
        print("\n[STEP 3] 生成审计报告...")
        report = self.generate_report()

        if not dry_run:
            self._ensure_directories()

            # 保存报告
            date_str = datetime.now().strftime("%y%m%d")
            report_path = OUTPUT_DIR / f"audit_report_{date_str}.md"
            report_path.write_text(report, encoding="utf-8")
            print(f"[OUTPUT] 审计报告已保存: {report_path}")

            # 保存黑名单建议
            blacklist_path = OUTPUT_DIR / "suggested_blacklist_update.json"
            self.save_blacklist_json(blacklist_path)
        else:
            print("\n[DRY RUN] 报告预览:")
            print("-" * 40)
            print(report)

        # 打印摘要
        print("\n" + "=" * 60)
        print("审计完成!")
        print("=" * 60)
        print(f"总分: {self.audit_result.total_score}")
        print(f"准确率: {self.audit_result.correct_count / max(1, self.audit_result.total_sampled) * 100:.1f}%")
        print(f"  - FN (漏网): {self.audit_result.fn_count}")
        print(f"  - FP (误杀): {self.audit_result.fp_count}")
        print(f"  - 逻辑不一致: {self.audit_result.logic_inconsistency_count}")
        print(f"  - 正确: {self.audit_result.correct_count}")
        print("=" * 60)


def main():
    """主入口"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Triage Auditor Agent v1.0 - 投研分诊质量审计"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="仅模拟运行，不保存报告"
    )
    parser.add_argument(
        "--no-llm",
        action="store_true",
        help="不使用 LLM，使用规则评估"
    )
    parser.add_argument(
        "--pass-samples",
        type=int,
        default=50,
        help="PASS 抽样数量 (默认: 50)"
    )
    parser.add_argument(
        "--trash-samples",
        type=int,
        default=10,
        help="TRASH 抽样数量 (默认: 10)"
    )
    parser.add_argument(
        "--failed-samples",
        type=int,
        default=5,
        help="FAILED 抽样数量 (默认: 5)"
    )

    args = parser.parse_args()

    # 更新抽样配置
    SAMPLE_CONFIG["pass"] = args.pass_samples
    SAMPLE_CONFIG["trash"] = args.trash_samples
    SAMPLE_CONFIG["failed"] = args.failed_samples

    agent = TriageAuditorAgent(use_llm=not args.no_llm)
    agent.run(dry_run=args.dry_run)


if __name__ == "__main__":
    main()
