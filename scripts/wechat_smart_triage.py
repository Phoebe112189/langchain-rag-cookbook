#!/usr/bin/env python3
"""
Strategic Triage Agent v3.0
微信公众号投研分流预处理 Agent

功能：
1. 物理审计：文件大小过滤 (<200B)
2. 战略过滤：白名单/黑名单供应链识别
3. 黑天鹅突破检测：硬核技术突破识别
4. 时效性分诊：T1/T2/T3 分类与过期标记
"""

import os
import re
import shutil
import hashlib
from datetime import datetime, timedelta
from pathlib import Path
from typing import Optional, Tuple, List, Dict, Set
from dataclasses import dataclass, field
import yaml

# ============================================================================
# 路径配置
# ============================================================================
BASE_DOC_PATH = Path("/Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook/documents")
INPUT_DIR = BASE_DOC_PATH / "微信公众号md"
OUTPUT_DIR = BASE_DOC_PATH / "cleaned_input"
MAINTENANCE_DIR = INPUT_DIR / "维护清单"
TRASH_BIN = MAINTENANCE_DIR / "trash_bin"

# 日志文件
FAILED_SCRAPES_LOG = MAINTENANCE_DIR / "failed_scrapes.md"
DAILY_INDEX_LOG = MAINTENANCE_DIR / "wechat_daily_index.md"

# 文件大小阈值 (bytes)
MIN_FILE_SIZE = 200

# 时效性阈值 (天)
STALE_THRESHOLD_DAYS = 180

# ============================================================================
# 融合版词库 - NVIDIA 算力链
# ============================================================================
NVIDIA_CHAIN = {
    # === NVIDIA 核心 (任何涉及 NVIDIA 的内容都应放行) ===
    "core": [
        "NVIDIA", "英伟达", "NVDA",
        "Jensen Huang", "黄仁勋",
        "CUDA", "cuDNN",
        "H100", "H200", "B100", "B200", "GB200",
        "A100", "A800", "H800",
        "DGX", "HGX",
        "NVLink", "NVSwitch",
    ],
    # === 存储 (HBM/DDR5) ===
    "storage": [
        "SK Hynix", "SK海力士", "海力士",
        "Samsung", "三星", "Samsung HBM",
        "Micron", "美光",
        "澜起科技", "Montage",
        "聚辰股份",
        "HBM", "HBM2", "HBM2E", "HBM3", "HBM3E",
        "DDR5", "GDDR6", "GDDR7",
    ],
    # === 先进封装 (CoWoS) ===
    "packaging": [
        "TSMC", "台积电", "台机电",
        "Amkor", "安靠",
        "日月光", "ASE",
        "通富微电",
        "长电科技",
        "华天科技",
        "环旭电子",
        "CoWoS", "CoWoS-S", "CoWoS-L",
        "先进封装", "2.5D封装", "3D封装",
        "ABF载板", "欣兴电子", "南亚电路",
        "Chiplet", "小芯片",
    ],
    # === 光模块 (800G/1.6T) ===
    "optical": [
        "中际旭创", "InnoLight",
        "新易盛", "Eoptolink",
        "天孚通信", "TFC",
        "Coherent", "II-VI",
        "Lumentum",
        "光迅科技",
        "华工科技",
        "源杰科技",
        "800G", "1.6T", "光模块",
        "CPO", "共封装光学",
        "硅光子", "Silicon Photonics",
        "LPO", "线性驱动光模块",
    ],
    # === PCB/覆铜板 ===
    "pcb": [
        "沪电股份",
        "胜宏科技",
        "生益科技",
        "台光电子", "EMC",
        "鹏鼎控股",
        "深南电路",
        "覆铜板", "CCL",
        "高频PCB", "高速PCB",
    ],
    # === 散热/液冷 ===
    "thermal": [
        "Vertiv", "维谛",
        "英维克", "Envicool",
        "鸿海", "富士康", "Foxconn", "工业富联",
        "双鸿科技",
        "健策精密",
        "奇鋐科技",
        "超众科技",
        "液冷", "冷板式液冷", "浸没式液冷",
        "散热模组", "VC均热板",
        "数据中心散热",
    ],
}

# ============================================================================
# 融合版词库 - Tesla 机器人与 FSD 链
# ============================================================================
TESLA_CHAIN = {
    # === 执行器/减速器 ===
    "actuator": [
        "三花智控", "Sanhua",
        "拓普集团", "Tuopu",
        "绿的谐波",
        "中大力德",
        "谐波减速器", "RV减速器",
        "行星减速器",
    ],
    # === 电机/丝杠 ===
    "motor": [
        "鸣志电器",
        "恒立液压",
        "贝斯特",
        "汇川技术",
        "步科股份",
        "禾川科技",
        "北特科技",
        "五洲新春",
        "秦川机床",
        "行星滚柱丝杠", "滚珠丝杠",
        "伺服电机", "直线电机",
    ],
    # === 传感器/视觉 ===
    "sensor": [
        "韦尔股份", "Omnivision",
        "联创电子",
        "舜宇光学",
        "柯力传感",
        "昊志机电",
        "奥比中光",
        "奥普特",
        "力传感器", "六维力传感器",
        "触觉传感器", "MEMS传感器",
    ],
    # === 自动驾驶算力 ===
    "fsd": [
        "Tesla", "特斯拉",
        "Dojo", "FSD",
        "地平线", "Horizon Robotics",
        "黑芝麻智能",
        "Mobileye",
        "自动驾驶芯片",
    ],
    # === 核心关键词 ===
    "core": [
        "Optimus", "Tesla Bot",
        "人形机器人", "Humanoid",
        "具身智能", "Embodied AI",
        "机器人本体",
    ],
}

# ============================================================================
# 融合版词库 - Google/TPU 链
# ============================================================================
GOOGLE_CHAIN = {
    # === ASIC 设计 ===
    "asic": [
        "Broadcom", "博通",
        "Marvell", "马威尔",
        "TPU", "TPUv4", "TPUv5", "TPUv6",
        "Trillium",
        "Custom ASIC", "定制芯片",
        "Axion",
    ],
    # === 光连接 ===
    "optical": [
        "中际旭创",
        "天孚通信",
    ],
    # === 服务器代工 ===
    "odm": [
        "广达", "Quanta",
        "纬颖", "Wiwynn",
        "鸿海", "工业富联",
        "英业达",
        "AI服务器",
    ],
}

# ============================================================================
# 融合版词库 - 阿里专项
# ============================================================================
ALIBABA_WHITELIST = [
    "阿里巴巴", "BABA", "Alibaba",
    "天猫", "Tmall",
    "淘宝", "Taobao",
    "阿里云", "Aliyun", "AliCloud",
    "蚂蚁集团", "Ant Group",
    "达摩院", "DAMO",
    "平头哥", "T-Head",
    "倚天", "Yitian",
    "阿里通义", "通义实验室",  # 通义千问在 LLM 噪音中，但阿里通义技术应放行
    "Qwen3",  # Qwen3-VL 等模型架构
]

# ============================================================================
# 战略黑名单 - Apple 低壁垒消费电子链
# ============================================================================
APPLE_BLACKLIST = {
    # === 组装/代工 (仅限消费电子) ===
    "assembly": [
        "立讯精密.*手机", "立讯精密.*组装",
        "歌尔股份.*耳机", "歌尔股份.*TWS",
        "工业富联.*手机壳", "工业富联.*机壳",
        r"\b代工\b", r"\bEMS\b", "OEM组装",
    ],
    # === 结构件/功能件 ===
    "structure": [
        "蓝思科技", "盖板玻璃", "玻璃盖板",
        "伯恩光学",
        "领益智造", "模切件",
        "长盈精密.*中框",
        "可成科技", "手机机壳",
        "鸿腾精密.*连接器",
    ],
    # === 电池/声学 ===
    "battery_acoustic": [
        "欣旺达.*消费", "德赛电池.*手机",
        "手机电池包",
        "瑞声科技",  # 移除 AAC，容易误判
        "声学模组",
        "手机数据线",
        "触控模组",
        "FPC软板",
    ],
}

# ============================================================================
# 中国 LLM 营销噪音黑名单
# ============================================================================
LLM_NOISE_BLACKLIST = {
    # === 通用 LLM 品牌 (除非涉及架构创新) ===
    # 注意：短关键词需要使用词边界匹配避免误判
    "brands": [
        r"\bKimi\b", "月之暗面",
        "通义千问", r"\bQwen\b",
        "豆包", "字节.*豆包",
        "文心一言", "百度.*文心",
        "星火大模型", "讯飞.*星火",
        "智谱AI", r"\bGLM\b", "ChatGLM",
        "百川智能", r"\bBaichuan\b",
        "MiniMax",
        "零一万物", r"Yi-\d+",  # Yi-34B, Yi-6B 等具体模型名
    ],
    # === 噪音信号词 ===
    "noise_signals": [
        "版本对比", "横评",
        "使用教程", "入门指南",
        "注册体验", "新手教程",
        "API.*调用.*教程",
        "prompt.*技巧", "提示词.*技巧",
        "如何使用",
        "保姆级教程",
    ],
    # === 营销话术 ===
    "marketing": [
        "全球首发",
        "拳打.*GPT", "脚踢.*Claude",
        "吊打", "碾压",
        "遥遥领先",
        "国产之光",
    ],
}

# ============================================================================
# 黑天鹅技术突破识别词库
# ============================================================================
BLACK_SWAN_SIGNALS = {
    # === 架构创新 ===
    "architecture": [
        r"DeepSeek.?V3",
        r"DeepSeek.?V4",
        r"MoE.*架构",
        r"Mixture.*of.*Experts",
        r"推理成本.*降低.*[5-9][0-9]%",
        r"推理成本.*降低.*10[x倍]",
        r"训练成本.*降低.*[5-9][0-9]%",
        r"10x.*效率",
        r"Scaling.*Law.*突破",
        r"新架构",
        r"架构创新",
        r"跨架构迁移",
    ],
    # === 存储器突破 ===
    "memory": [
        r"CXMT.*HBM",
        r"长鑫存储.*HBM",
        r"YMTC.*3D.*NAND",
        r"长江存储.*量产",
        r"12nm.*DRAM.*良率",
        r"HBM3[eE].*试产",
        r"存储.*良率.*[8-9][0-9]%",
    ],
    # === 光刻/先进制程 ===
    "lithography": [
        r"国产.*EUV.*掩模",
        r"EUV.*光源.*交付",
        r"浸没式.*光源",
        r"SAQP.*工艺.*量产",
        r"中芯国际.*7nm",
        r"中芯国际.*5nm",
        r"N\+[12].*工艺",
    ],
    # === 具身智能突破 ===
    "embodied": [
        r"端到端.*学习",
        r"端到端.*神经网络",
        r"World.*Model",
        r"世界模型",
        r"大脑感知模型",
        r"执行器.*精度.*0\.0[0-9]mm",
        r"执行器.*精度.*毫米级",
        r"灵巧手.*突破",
        r"仿生执行器",
    ],
    # === 定价权冲击 ===
    "pricing_power": [
        r"国产替代.*[3-9][0-9]%",
        r"单价.*下降.*[3-9][0-9]%",
        r"成本.*降低.*[5-9][0-9]%",
        r"打破.*垄断.*量产",
        r"突破封锁.*量产",
    ],
}

# === 硬核验证标识 (必须同时存在才算有效) ===
VERIFICATION_SIGNALS = [
    r"[Bb]enchmark",
    r"GitHub.*[0-9]+[kK]?\+?\s*[Ss]tars?",
    r"GitHub.*[Ff]ork",
    r"arXiv",
    r"[Pp]aper",
    r"论文",
    r"开源代码",
    r"API.*用户.*流失",
    r"订阅.*取消",
    r"实测",
    r"复现",
]

# === 营销噪音 (黑天鹅伪信号) ===
BLACK_SWAN_NOISE = [
    r"打破垄断(?!.*量产)",
    r"遥遥领先",
    r"明年.*量产.*光刻机",
    r"攻克.*[35]nm",
    r"机器人.*端茶倒水",
    r"灵活如人",
    r"全球首发",
    r"拳打.*脚踢",
]

# ============================================================================
# M7 + TSMC 战略博弈关键词
# ============================================================================
M7_STRATEGIC = {
    "entities": [
        "AAPL", "Apple", "苹果",
        "MSFT", "Microsoft", "微软",
        "NVDA", "NVIDIA", "英伟达",
        "GOOGL", "Google", "谷歌", "Alphabet",
        "AMZN", "Amazon", "亚马逊",
        "META", "Facebook", "Meta",
        "TSLA", "Tesla", "特斯拉",
        "TSM", "TSMC", "台积电",
    ],
    "strategic_signals": [
        "预期差",
        "博弈",
        "估值重估",
        "战略布局",
        "竞争格局",
        "护城河",
        "定价权",
        "资本开支",
        "CapEx",
    ],
}

# ============================================================================
# 时效性分类关键词
# ============================================================================
TIMELINESS_KEYWORDS = {
    "T1_realtime": [
        "晨报", "早报", "快讯",
        "盘前", "盘后", "收盘",
        "异动", "涨停", "跌停",
        "财报速递", "业绩快报",
    ],
    "T2_fundamental": [
        "技术原理", "深度解析",
        "产业链", "产业图谱",
        "技术路线", "工艺流程",
        "行业研究", "深度报告",
        "白皮书",
    ],
    "T3_strategic": [
        "竞争格局", "护城河",
        "商业模式", "盈利模式",
        "战略分析", "博弈分析",
        "预期差", "估值",
    ],
}

# ============================================================================
# 数据结构
# ============================================================================
@dataclass
class TriageResult:
    """分诊结果"""
    file_path: Path
    eid: str = ""
    research_type: str = "T2"  # T1/T2/T3
    priority: int = 5  # 1-10
    is_stale: bool = False
    strategic_alert: bool = False
    action: str = "pass"  # pass, block, trash
    block_reason: str = ""
    matched_chains: List[str] = field(default_factory=list)
    source_account: str = ""
    publish_date: Optional[datetime] = None

    def to_frontmatter(self) -> str:
        """生成 YAML front-matter"""
        data = {
            "eid": self.eid,
            "research_type": self.research_type,
            "priority": self.priority,
            "is_stale": self.is_stale,
            "strategic_alert": self.strategic_alert,
            "source_account": self.source_account,
            "matched_chains": self.matched_chains,
            "triage_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        }
        if self.publish_date:
            data["publish_date"] = self.publish_date.strftime("%Y-%m-%d")
        return f"---\n{yaml.dump(data, allow_unicode=True, default_flow_style=False)}---\n\n"


class StrategicTriageAgent:
    """投研分流预处理 Agent"""

    def __init__(self):
        self._ensure_directories()
        self.processed_count = 0
        self.trash_count = 0
        self.block_count = 0
        self.pass_count = 0
        self.alert_count = 0
        self.daily_index: Dict[str, List[Tuple[str, str]]] = {}  # account -> [(title, result)]

    def _ensure_directories(self):
        """确保必要目录存在"""
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        MAINTENANCE_DIR.mkdir(parents=True, exist_ok=True)
        TRASH_BIN.mkdir(parents=True, exist_ok=True)

    def _generate_eid(self, file_path: Path, content: str) -> str:
        """生成文档唯一标识"""
        hash_input = f"{file_path.name}:{content[:500]}"
        return hashlib.md5(hash_input.encode()).hexdigest()[:12]

    def _extract_source_account(self, file_path: Path) -> str:
        """从路径提取公众号名称"""
        parts = file_path.parts
        # 查找 "微信" 目录后的下一级目录
        for i, part in enumerate(parts):
            if part == "微信" and i + 1 < len(parts):
                return parts[i + 1]
        return "unknown"

    def _extract_publish_date(self, content: str) -> Optional[datetime]:
        """尝试提取发布日期"""
        # 常见日期格式
        patterns = [
            r"(\d{4})[年/\-.](\d{1,2})[月/\-.](\d{1,2})[日号]?",
            r"(\d{4})(\d{2})(\d{2})",
        ]
        for pattern in patterns:
            match = re.search(pattern, content[:1000])  # 只搜索前1000字符
            if match:
                try:
                    year, month, day = int(match.group(1)), int(match.group(2)), int(match.group(3))
                    if 2020 <= year <= 2030 and 1 <= month <= 12 and 1 <= day <= 31:
                        return datetime(year, month, day)
                except ValueError:
                    continue
        return None

    def _clean_content_for_analysis(self, content: str) -> str:
        """
        清理内容，移除公众号简介等模板文本
        避免模板中的关键词导致误判
        """
        # 移除常见的公众号简介模板
        patterns_to_remove = [
            r"_专注.*?欢迎关注！_",  # AIGC开放社区等公众号简介
            r"关注微软.*?的发展和.*?应用.*?落地",
            r"聚焦.*?开发者生态",
            r"在小说阅读器中沉浸阅读",
            r"原创\s+\S+\s+\S+\s+\[.*?\]\(javascript:void\(0\);\)",
        ]
        cleaned = content
        for pattern in patterns_to_remove:
            cleaned = re.sub(pattern, "", cleaned, flags=re.DOTALL)
        return cleaned

    def _check_keyword_match(self, content: str, keywords: List[str]) -> List[str]:
        """检查关键词匹配"""
        matched = []
        content_lower = content.lower()
        for kw in keywords:
            # 支持正则表达式
            if any(c in kw for c in ['.', '*', '+', '?', '[', ']', '(', ')', '\\']):
                if re.search(kw, content, re.IGNORECASE):
                    matched.append(kw)
            else:
                if kw.lower() in content_lower:
                    matched.append(kw)
        return matched

    def _check_chain_match(self, content: str, chain_dict: Dict[str, List[str]]) -> Tuple[bool, List[str]]:
        """检查供应链匹配"""
        all_matched = []
        for category, keywords in chain_dict.items():
            matched = self._check_keyword_match(content, keywords)
            if matched:
                all_matched.extend([f"{category}:{m}" for m in matched])
        return len(all_matched) > 0, all_matched

    # =========================================================================
    # Level 1: 物理审计
    # =========================================================================
    def level1_physical_audit(self, file_path: Path) -> Tuple[bool, str]:
        """
        第一级：物理审计
        Returns: (should_trash, reason)
        """
        file_size = file_path.stat().st_size
        if file_size < MIN_FILE_SIZE:
            return True, f"文件过小（{file_size}B < {MIN_FILE_SIZE}B）需手动确认抓取完整性"
        return False, ""

    # =========================================================================
    # Level 2: 战略过滤
    # =========================================================================
    def level2_strategic_filter(self, content: str, result: TriageResult) -> None:
        """
        第二级：战略过滤 - 白名单/黑名单识别
        """
        # === 白名单检测 ===

        # 阿里专项 - 全量放行
        alibaba_match = self._check_keyword_match(content, ALIBABA_WHITELIST)
        if alibaba_match:
            result.matched_chains.append("alibaba")
            result.priority = max(result.priority, 7)
            return

        # NVIDIA 链检测
        nv_match, nv_details = self._check_chain_match(content, NVIDIA_CHAIN)
        if nv_match:
            result.matched_chains.extend(nv_details)
            result.priority = max(result.priority, 8)

        # Tesla 链检测
        tesla_match, tesla_details = self._check_chain_match(content, TESLA_CHAIN)
        if tesla_match:
            result.matched_chains.extend(tesla_details)
            result.priority = max(result.priority, 7)

        # Google 链检测
        google_match, google_details = self._check_chain_match(content, GOOGLE_CHAIN)
        if google_match:
            result.matched_chains.extend(google_details)
            result.priority = max(result.priority, 7)

        # === 黑名单检测 (仅在无白名单命中时生效) ===
        if not result.matched_chains:
            # Apple 低壁垒链检测
            apple_match, apple_details = self._check_chain_match(content, APPLE_BLACKLIST)
            if apple_match:
                result.action = "block"
                result.block_reason = f"Apple低壁垒消费电子: {', '.join(apple_details[:3])}"
                result.priority = 2
                return

            # LLM 营销噪音检测
            for category, keywords in LLM_NOISE_BLACKLIST.items():
                matched = self._check_keyword_match(content, keywords)
                if matched:
                    # 检查是否涉及架构创新 (例外)
                    arch_match = self._check_keyword_match(content, BLACK_SWAN_SIGNALS.get("architecture", []))
                    if not arch_match:
                        result.action = "block"
                        result.block_reason = f"LLM营销噪音: {', '.join(matched[:3])}"
                        result.priority = 2
                        return

    # =========================================================================
    # Level 3: 黑天鹅突破检测
    # =========================================================================
    def level3_breakthrough_detection(self, content: str, result: TriageResult) -> None:
        """
        第三级：黑天鹅技术突破识别
        采用"有罪推定"逻辑
        """
        if result.action == "block":
            return

        # 检测突破信号
        breakthrough_matched = []
        for category, patterns in BLACK_SWAN_SIGNALS.items():
            for pattern in patterns:
                if re.search(pattern, content, re.IGNORECASE):
                    breakthrough_matched.append(f"{category}:{pattern}")

        if not breakthrough_matched:
            return

        # 检测营销噪音 (伪信号)
        noise_matched = []
        for pattern in BLACK_SWAN_NOISE:
            if re.search(pattern, content, re.IGNORECASE):
                noise_matched.append(pattern)

        # 检测硬核验证标识
        verification_matched = []
        for pattern in VERIFICATION_SIGNALS:
            if re.search(pattern, content, re.IGNORECASE):
                verification_matched.append(pattern)

        # 判定逻辑：
        # 1. 有突破信号 + 有验证标识 + 无噪音 -> strategic_alert = True
        # 2. 有突破信号 + 有噪音 -> 降级为噪音
        # 3. 有突破信号 + 无验证 -> 不标记 alert

        if breakthrough_matched and not noise_matched and verification_matched:
            result.strategic_alert = True
            result.priority = 10
            result.matched_chains.extend([f"breakthrough:{m}" for m in breakthrough_matched[:5]])
        elif breakthrough_matched and noise_matched:
            # 有突破信号但有噪音，降级但不拦截
            result.priority = min(result.priority, 4)

    # =========================================================================
    # Level 4: 时效性分诊
    # =========================================================================
    def level4_triage(self, content: str, result: TriageResult) -> None:
        """
        第四级：时效性与价值分诊
        """
        if result.action == "block":
            return

        # 确定 research_type
        t1_match = self._check_keyword_match(content, TIMELINESS_KEYWORDS["T1_realtime"])
        t2_match = self._check_keyword_match(content, TIMELINESS_KEYWORDS["T2_fundamental"])
        t3_match = self._check_keyword_match(content, TIMELINESS_KEYWORDS["T3_strategic"])

        # M7 战略博弈检测
        m7_entity_match = self._check_keyword_match(content, M7_STRATEGIC["entities"])
        m7_signal_match = self._check_keyword_match(content, M7_STRATEGIC["strategic_signals"])

        if t3_match or (m7_entity_match and m7_signal_match):
            result.research_type = "T3"
            if m7_entity_match:
                result.matched_chains.extend([f"M7:{m}" for m in m7_entity_match[:3]])
        elif t1_match:
            result.research_type = "T1"
        else:
            result.research_type = "T2"

        # 时效性硬限制 (仅对 T3 战略分析类)
        if result.research_type == "T3" and result.publish_date:
            age_days = (datetime.now() - result.publish_date).days
            if age_days > STALE_THRESHOLD_DAYS:
                result.is_stale = True
                result.priority = min(result.priority, 3)

    # =========================================================================
    # 主处理流程
    # =========================================================================
    def process_file(self, file_path: Path) -> TriageResult:
        """处理单个文件"""
        result = TriageResult(file_path=file_path)
        result.source_account = self._extract_source_account(file_path)

        # Level 1: 物理审计
        should_trash, trash_reason = self.level1_physical_audit(file_path)
        if should_trash:
            result.action = "trash"
            result.block_reason = trash_reason
            return result

        # 读取文件内容
        try:
            raw_content = file_path.read_text(encoding="utf-8")
        except Exception as e:
            result.action = "trash"
            result.block_reason = f"读取失败: {str(e)}"
            return result

        # 生成 EID (使用原始内容)
        result.eid = self._generate_eid(file_path, raw_content)

        # 提取发布日期 (使用原始内容)
        result.publish_date = self._extract_publish_date(raw_content)

        # 清理内容用于关键词分析 (移除模板文本)
        content = self._clean_content_for_analysis(raw_content)

        # Level 2: 战略过滤
        self.level2_strategic_filter(content, result)

        # Level 3: 黑天鹅突破检测
        self.level3_breakthrough_detection(content, result)

        # Level 4: 时效性分诊
        self.level4_triage(content, result)

        return result

    def execute_action(self, result: TriageResult) -> None:
        """执行分诊动作（实际文件操作）"""
        file_path = result.file_path

        if result.action == "trash":
            # 移动到废弃目录
            dest = TRASH_BIN / file_path.name
            # 处理重名
            counter = 1
            while dest.exists():
                dest = TRASH_BIN / f"{file_path.stem}_{counter}{file_path.suffix}"
                counter += 1
            shutil.move(str(file_path), str(dest))
            self._log_failed_scrape(file_path, result.block_reason)

        elif result.action == "block":
            # 拦截但不移动，仅记录
            pass

        else:  # pass
            # 写入清理后的文件
            try:
                content = file_path.read_text(encoding="utf-8")

                # 检查是否已有 front-matter
                if content.startswith("---"):
                    # 移除旧的 front-matter
                    end_idx = content.find("---", 3)
                    if end_idx != -1:
                        content = content[end_idx + 3:].lstrip()

                # 添加新的 front-matter
                new_content = result.to_frontmatter() + content

                # 输出文件名：使用源公众号作为前缀
                safe_name = re.sub(r'[<>:"/\\|?*]', '_', file_path.stem)
                output_name = f"{result.source_account}_{safe_name}.md"
                output_path = OUTPUT_DIR / output_name

                # 处理重名
                counter = 1
                while output_path.exists():
                    output_path = OUTPUT_DIR / f"{result.source_account}_{safe_name}_{counter}.md"
                    counter += 1

                output_path.write_text(new_content, encoding="utf-8")

            except Exception as e:
                print(f"[ERROR] 写入失败: {file_path} - {e}")

        # 记录到日志索引
        self._update_daily_index(result)

    def _log_failed_scrape(self, file_path: Path, reason: str) -> None:
        """记录失败的抓取"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"| {timestamp} | {file_path.name} | {reason} |\n"

        # 确保日志文件存在且有表头
        if not FAILED_SCRAPES_LOG.exists():
            header = "# 失败抓取记录\n\n| 时间 | 文件名 | 原因 |\n|------|--------|------|\n"
            FAILED_SCRAPES_LOG.write_text(header, encoding="utf-8")

        with open(FAILED_SCRAPES_LOG, "a", encoding="utf-8") as f:
            f.write(log_entry)

    def _update_daily_index(self, result: TriageResult) -> None:
        """更新每日索引"""
        account = result.source_account
        title = result.file_path.stem

        if result.action == "trash":
            status = "TRASH"
        elif result.action == "block":
            status = f"BLOCK({result.block_reason[:20]})"
        elif result.strategic_alert:
            status = "ALERT-P10"
        elif result.is_stale:
            status = f"STALE-{result.research_type}"
        else:
            status = f"{result.research_type}-P{result.priority}"

        if account not in self.daily_index:
            self.daily_index[account] = []
        self.daily_index[account].append((title, status))

    def _write_daily_index(self) -> None:
        """写入每日索引"""
        timestamp = datetime.now().strftime("%Y-%m-%d")

        content = f"# 微信公众号分诊索引 - {timestamp}\n\n"
        content += f"## 统计\n\n"
        content += f"- 处理总数: {self.processed_count}\n"
        content += f"- 通过: {self.pass_count}\n"
        content += f"- 拦截: {self.block_count}\n"
        content += f"- 废弃: {self.trash_count}\n"
        content += f"- 战略警报: {self.alert_count}\n\n"

        content += "## 按公众号分类\n\n"

        for account, items in sorted(self.daily_index.items()):
            content += f"### {account}\n\n"
            for title, status in items:
                content += f"- [{status}] {title[:50]}{'...' if len(title) > 50 else ''}\n"
            content += "\n"

        # 追加模式
        if DAILY_INDEX_LOG.exists():
            existing = DAILY_INDEX_LOG.read_text(encoding="utf-8")
            content = existing + "\n---\n\n" + content

        DAILY_INDEX_LOG.write_text(content, encoding="utf-8")

    def run(self, dry_run: bool = False) -> None:
        """
        运行分诊流程

        Args:
            dry_run: 仅模拟，不实际移动/写入文件
        """
        print("=" * 60)
        print("Strategic Triage Agent v3.0")
        print("=" * 60)
        print(f"输入目录: {INPUT_DIR}")
        print(f"输出目录: {OUTPUT_DIR}")
        print(f"维护目录: {MAINTENANCE_DIR}")
        print(f"模式: {'DRY RUN' if dry_run else 'EXECUTE'}")
        print("=" * 60)

        # 收集所有 MD 文件 (排除维护清单目录)
        all_files = []
        for md_file in INPUT_DIR.rglob("*.md"):
            # 排除维护清单目录
            if "维护清单" in str(md_file):
                continue
            all_files.append(md_file)

        print(f"\n找到 {len(all_files)} 个 Markdown 文件\n")

        # 处理每个文件
        for i, file_path in enumerate(all_files, 1):
            self.processed_count += 1
            result = self.process_file(file_path)

            # 输出进度
            status_icon = {
                "trash": "🗑️",
                "block": "🚫",
                "pass": "✅" if not result.strategic_alert else "🚨",
            }[result.action]

            print(f"[{i}/{len(all_files)}] {status_icon} {file_path.name[:40]}... -> {result.action.upper()}")

            if result.strategic_alert:
                print(f"         🔔 STRATEGIC ALERT: {', '.join(result.matched_chains[:3])}")

            # 更新统计计数 (dry-run 时也统计)
            if result.action == "trash":
                self.trash_count += 1
            elif result.action == "block":
                self.block_count += 1
            else:  # pass
                self.pass_count += 1
                if result.strategic_alert:
                    self.alert_count += 1

            # 实际执行文件操作
            if not dry_run:
                self.execute_action(result)

        # 写入每日索引
        if not dry_run:
            self._write_daily_index()

        # 打印统计
        print("\n" + "=" * 60)
        print("处理完成!")
        print("=" * 60)
        print(f"总计处理: {self.processed_count}")
        print(f"  - 通过 (PASS): {self.pass_count}")
        print(f"  - 拦截 (BLOCK): {self.block_count}")
        print(f"  - 废弃 (TRASH): {self.trash_count}")
        print(f"  - 战略警报: {self.alert_count}")
        print("=" * 60)


def main():
    """主入口"""
    import argparse

    parser = argparse.ArgumentParser(
        description="Strategic Triage Agent v3.0 - 微信公众号投研分流预处理"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="仅模拟运行，不实际修改文件"
    )
    parser.add_argument(
        "--single",
        type=str,
        help="处理单个文件（调试用）"
    )

    args = parser.parse_args()

    agent = StrategicTriageAgent()

    if args.single:
        # 单文件调试模式
        file_path = Path(args.single)
        if not file_path.exists():
            print(f"文件不存在: {file_path}")
            return
        result = agent.process_file(file_path)
        print("\n分诊结果:")
        print(f"  EID: {result.eid}")
        print(f"  Action: {result.action}")
        print(f"  Research Type: {result.research_type}")
        print(f"  Priority: {result.priority}")
        print(f"  Strategic Alert: {result.strategic_alert}")
        print(f"  Is Stale: {result.is_stale}")
        print(f"  Source Account: {result.source_account}")
        print(f"  Matched Chains: {result.matched_chains}")
        if result.block_reason:
            print(f"  Block Reason: {result.block_reason}")
        print("\nFront-matter:")
        print(result.to_frontmatter())
    else:
        agent.run(dry_run=args.dry_run)


if __name__ == "__main__":
    main()
