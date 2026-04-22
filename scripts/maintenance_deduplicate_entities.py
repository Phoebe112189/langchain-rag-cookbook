"""
一次性维护脚本：基于核心链主 (master_entities2) 对 Neo4j 存量 Entity 做深度合并与规范化

逻辑：
1. 加载 get_eid_by_text / MASTER_ENTITIES2（宪法）
2. 遍历 Neo4j 中所有 (e:Entity) 节点
3. EID 映射：先 get_eid_by_text(e.name)；若无匹配，则模糊匹配：若 name 包含任一规范名或别名，判定为该 eid（强制清理如 name 含「台积电」「英伟达」「美联储」但 eid 为空的残留节点）
4. 安全合并：同 eid 多节点时迁移关系到规范节点并删除别名节点；唯一节点时仅更新属性
5. 为合并/更新后的节点设置 last_refined_at = timestamp()
"""

import os
import sys
import re
import logging
from pathlib import Path
from typing import List, Dict, Tuple, Optional, Any
from collections import defaultdict

from neo4j import GraphDatabase
from dotenv import load_dotenv

# 保证从项目根目录可导入 config.master_entities2
_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

load_dotenv(_ROOT / ".env")

from config.master_entities2 import get_eid_by_text, MASTER_ENTITIES2

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# 关系类型仅允许字母数字下划线，防止 Cypher 注入
REL_TYPE_PATTERN = re.compile(r"^[A-Za-z0-9_]+$")


def _normalize_name(raw: Any) -> Optional[str]:
    """Neo4j 可能返回 str 或 list，统一为 str。"""
    if raw is None:
        return None
    if isinstance(raw, list):
        if not raw:
            return None
        raw = raw[0]
    s = str(raw).strip() if raw else ""
    return s if s else None


def get_eid_by_text_fuzzy(name: Optional[Any]) -> Optional[str]:
    """
    先精确匹配 get_eid_by_text(name)；若无结果，则模糊匹配：
    若节点 name 包含（CONTAINS）Master 列表中任一规范名或别名，则判定为该 eid。
    多实体同时匹配时取「匹配串最长」的 eid，避免短串误伤（如「电」匹配到多个）。
    """
    name = _normalize_name(name)
    if not name:
        return None
    exact = get_eid_by_text(name)
    if exact:
        return exact
    name_lower = name.strip().lower()
    best_eid: Optional[str] = None
    best_len = 0
    for eid, ent in MASTER_ENTITIES2.items():
        canonical = (ent.get("canonical_name") or "").strip()
        aliases = ent.get("aliases") or []
        candidates = [canonical] + [str(a).strip() for a in aliases if a]
        for key in candidates:
            if not key:
                continue
            min_len = 2 if any(ord(c) > 127 for c in key) else 3
            if len(key) < min_len:
                # 英文/数字过短易误伤（如 MU->Elon Musk）；中文 2 字如「美光」保留
                continue
            if key.lower() in name_lower or key in name:
                if len(key) > best_len:
                    best_len = len(key)
                    best_eid = eid
    return best_eid


def get_driver():
    """创建 Neo4j 驱动（与项目内其他脚本一致）"""
    uri = os.getenv("NEO4J_URI", "neo4j://127.0.0.1:7687")
    user = os.getenv("NEO4J_USER", "neo4j")
    password = os.getenv("NEO4J_PASSWORD")
    if not password:
        raise ValueError("未设置 NEO4J_PASSWORD，无法连接 Neo4j")
    return GraphDatabase.driver(uri, auth=(user, password))


def fetch_all_entities(session) -> List[Dict[str, Any]]:
    """查询 Neo4j 中所有 Entity 节点：id, eid, name"""
    result = session.run("""
        MATCH (e:Entity)
        RETURN id(e) AS nid, e.eid AS eid, e.name AS name
    """)
    return [dict(record) for record in result]


def build_eid_to_nodes(
    entities: List[Dict],
    get_canonical_eid,
) -> Dict[str, List[Tuple[int, Optional[str], Optional[str]]]]:
    """
    将实体按「规范 eid」分组。仅包含能通过 get_canonical_eid(name) 识别为核心链主的节点。
    返回: { canonical_eid: [(nid, current_eid, name), ...], ... }
    """
    eid_to_nodes: Dict[str, List[Tuple[int, Optional[str], Optional[str]]]] = defaultdict(list)
    for row in entities:
        nid = row["nid"]
        name = _normalize_name(row.get("name"))
        current_eid = row.get("eid")
        if current_eid is not None and isinstance(current_eid, list):
            current_eid = current_eid[0] if current_eid else None
        elif current_eid is not None:
            current_eid = str(current_eid).strip() or None
        canonical_eid = get_canonical_eid(name) if name else None
        if not canonical_eid:
            continue
        eid_to_nodes[canonical_eid].append((nid, current_eid, name))
    return dict(eid_to_nodes)


def pick_canonical_node(
    nodes: List[Tuple[int, Optional[str], Optional[str]]],
    canonical_eid: str,
) -> Tuple[int, List[Tuple[int, Optional[str], Optional[str]]]]:
    """
    从同 eid 的节点列表中选出「规范节点」：优先已设置 eid=canonical_eid 的节点，否则取 nid 最小者。
    返回 (target_nid, list_of_duplicate_nids_with_info)。
    """
    # 优先 current_eid == canonical_eid 的节点（不区分大小写）
    ce_lower = canonical_eid.lower()
    with_match = [(nid, eid, name) for nid, eid, name in nodes if eid and eid.lower() == ce_lower]
    rest = [(nid, eid, name) for nid, eid, name in nodes if (eid or "").lower() != ce_lower]
    if with_match:
        target_nid = min(n[0] for n in with_match)
        duplicates = [n for n in nodes if n[0] != target_nid]
        return target_nid, duplicates
    target_nid = min(n[0] for n in nodes)
    duplicates = [n for n in nodes if n[0] != target_nid]
    return target_nid, duplicates


def get_relationship_types_and_ends(session, dup_nid: int) -> Tuple[List[Tuple[str, dict, int]], List[Tuple[str, dict, int]]]:
    """
    获取以 dup_nid 为起点的关系（出边）和以 dup_nid 为终点的关系（入边）。
    返回 (outgoing_list, incoming_list)，每项为 (rel_type, properties, other_node_id)。
    """
    outgoing = []
    incoming = []
    # 出边: (dup)-[r]->(other)
    out_result = session.run("""
        MATCH (dup:Entity)-[r]->(other)
        WHERE id(dup) = $dup_nid
        RETURN type(r) AS rel_type, properties(r) AS props, id(other) AS other_id
    """, dup_nid=dup_nid)
    for rec in out_result:
        rt = rec.get("rel_type") or ""
        if REL_TYPE_PATTERN.fullmatch(rt):
            outgoing.append((rt, dict(rec.get("props") or {}), rec["other_id"]))
    # 入边: (other)-[r]->(dup)
    in_result = session.run("""
        MATCH (other)-[r]->(dup:Entity)
        WHERE id(dup) = $dup_nid
        RETURN type(r) AS rel_type, properties(r) AS props, id(other) AS other_id
    """, dup_nid=dup_nid)
    for rec in in_result:
        rt = rec.get("rel_type") or ""
        if REL_TYPE_PATTERN.fullmatch(rt):
            incoming.append((rt, dict(rec.get("props") or {}), rec["other_id"]))
    return outgoing, incoming


def migrate_relationships_via_apoc(
    session,
    dup_nid: int,
    canon_nid: int,
) -> bool:
    """
    若 APOC 可用，使用 apoc.refactor.mergeNodes 将 dup 合并进 canon（保留 canon）。
    返回 True 表示已用 APOC 完成，False 表示未调用 APOC。
    """
    try:
        result = session.run("""
            MATCH (canon:Entity), (dup:Entity)
            WHERE id(canon) = $canon_nid AND id(dup) = $dup_nid
            CALL apoc.refactor.mergeNodes([canon, dup])
            YIELD node
            RETURN node
        """, canon_nid=canon_nid, dup_nid=dup_nid)
        result.consume()
        return True
    except Exception as e:
        logger.debug("APOC mergeNodes 不可用或失败，回退到手动迁移: %s", e)
        return False


def migrate_relationships_to_canonical(
    session,
    dup_nid: int,
    canon_nid: int,
    use_apoc: bool = True,
) -> None:
    """
    将 dup_nid 节点的所有关系迁移到 canon_nid，然后删除 dup。
    若 use_apoc 且 APOC 可用则使用 apoc.refactor.mergeNodes；否则用动态 Cypher 逐条 MERGE 后 DETACH DELETE dup。
    """
    if use_apoc and migrate_relationships_via_apoc(session, dup_nid, canon_nid):
        return
    outgoing, incoming = get_relationship_types_and_ends(session, dup_nid)
    # 出边: (canon)-[r:TYPE]->(other) ON CREATE SET r = $props
    for rel_type, props, other_id in outgoing:
        q = f"""
        MATCH (canon:Entity) WHERE id(canon) = $canon_nid
        MATCH (other) WHERE id(other) = $other_id
        MERGE (canon)-[r:{rel_type}]->(other)
        ON CREATE SET r = $props
        """
        session.run(q, canon_nid=canon_nid, other_id=other_id, props=props)
    # 入边: (other)-[r:TYPE]->(canon) ON CREATE SET r = $props
    for rel_type, props, other_id in incoming:
        q = f"""
        MATCH (other) WHERE id(other) = $other_id
        MATCH (canon:Entity) WHERE id(canon) = $canon_nid
        MERGE (other)-[r:{rel_type}]->(canon)
        ON CREATE SET r = $props
        """
        session.run(q, other_id=other_id, canon_nid=canon_nid, props=props)
    # 删除节点（Neo4j 会同时删除该节点上的所有关系）
    session.run("MATCH (dup:Entity) WHERE id(dup) = $dup_nid DETACH DELETE dup", dup_nid=dup_nid)


def update_entity_properties(
    session,
    nid: int,
    eid: str,
    canonical_name: str,
    sector: str,
) -> None:
    """将指定节点更新为规范 eid、name、sector，并设置 last_refined_at"""
    session.run("""
        MATCH (e:Entity)
        WHERE id(e) = $nid
        SET e.eid = $eid,
            e.name = $canonical_name,
            e.sector = $sector,
            e.last_refined_at = timestamp()
    """, nid=nid, eid=eid, canonical_name=canonical_name, sector=sector)


def apoc_merge_available(session) -> bool:
    """检测 APOC 的 apoc.refactor.mergeNodes 是否可用"""
    try:
        result = session.run("CALL dbms.procedures() YIELD name WHERE name = 'apoc.refactor.mergeNodes' RETURN count(*) AS c")
        row = result.single()
        return row and row.get("c", 0) > 0
    except Exception:
        return False


def run_dry_run(session) -> Dict[str, Any]:
    """
    仅计算并打印预期合并/更新计划，不写库。
    使用 get_eid_by_text_fuzzy（含精确+包含匹配），确保 name 含「台积电」「英伟达」「美联储」等残留节点也被纳入合并。
    返回统计：alias_nodes_merged（将被合并掉的别名节点数）、update_only_count、plans 等。
    """
    entities = fetch_all_entities(session)
    get_canonical_eid = get_eid_by_text_fuzzy
    eid_to_nodes = build_eid_to_nodes(entities, get_canonical_eid)

    plans = []
    alias_nodes_merged = 0
    update_only_count = 0

    for canonical_eid, nodes in sorted(eid_to_nodes.items()):
        master = MASTER_ENTITIES2.get(canonical_eid)
        canonical_name = (master or {}).get("canonical_name") or canonical_eid
        sector = (master or {}).get("sector") or ""

        target_nid, duplicates = pick_canonical_node(nodes, canonical_eid)

        if len(nodes) == 1:
            plans.append({
                "eid": canonical_eid,
                "action": "update_only",
                "nid": target_nid,
                "current_name": nodes[0][2],
                "canonical_name": canonical_name,
            })
            update_only_count += 1
        else:
            alias_nodes_merged += len(duplicates)
            plans.append({
                "eid": canonical_eid,
                "action": "merge",
                "target_nid": target_nid,
                "duplicate_nids": [d[0] for d in duplicates],
                "duplicate_names": [d[2] for d in duplicates],
                "canonical_name": canonical_name,
            })

    logger.info("========== 预期执行计划 (Dry-Run) ==========")
    for p in plans:
        if p["action"] == "update_only":
            logger.info("  [仅更新] eid=%s nid=%s 当前 name=%s -> name=%s",
                       p["eid"], p["nid"], p.get("current_name"), p["canonical_name"])
        else:
            logger.info("  [合并] eid=%s 保留 nid=%s，合并并删除别名节点 nids=%s (names=%s) -> 规范名 %s",
                        p["eid"], p["target_nid"], p["duplicate_nids"], p["duplicate_names"], p["canonical_name"])
    logger.info("-------------------------------------------")
    logger.info("  预期「仅更新」节点数: %d", update_only_count)
    logger.info("  预期合并的「台积电类」别名节点数: %d", alias_nodes_merged)
    logger.info("===========================================")

    return {
        "plans": plans,
        "alias_nodes_merged": alias_nodes_merged,
        "update_only_count": update_only_count,
        "eid_to_nodes": eid_to_nodes,
    }


def run_execute(session, dry_run_result: Dict[str, Any]) -> Dict[str, Any]:
    """
    根据 dry_run 结果实际执行：先做合并，再对每个规范节点做属性更新。
    返回实际合并的别名节点数、更新的节点数。
    """
    plans = dry_run_result.get("plans") or []
    stats = {"merged": 0, "updated": 0}

    for p in plans:
        canonical_eid = p["eid"]
        master = MASTER_ENTITIES2.get(canonical_eid)
        canonical_name = (master or {}).get("canonical_name") or canonical_eid
        sector = (master or {}).get("sector") or ""

        if p["action"] == "merge":
            target_nid = p["target_nid"]
            for dup_nid in p.get("duplicate_nids") or []:
                migrate_relationships_to_canonical(session, dup_nid, target_nid)
                stats["merged"] += 1
            update_entity_properties(session, target_nid, canonical_eid, canonical_name, sector)
            stats["updated"] += 1
        else:
            update_entity_properties(session, p["nid"], canonical_eid, canonical_name, sector)
            stats["updated"] += 1

    logger.info("========== 执行结果 ==========")
    logger.info("  已合并的别名节点数: %d", stats["merged"])
    logger.info("  已更新属性的节点数: %d", stats["updated"])
    logger.info("==============================")
    return stats


def main():
    import argparse
    parser = argparse.ArgumentParser(description="基于核心链主对 Neo4j Entity 做深度合并与规范化")
    parser.add_argument("--dry-run", action="store_true", help="仅打印预期合并计划，不写入")
    parser.add_argument("--execute", action="store_true", help="确认后实际执行（先 dry-run 再执行需用户二次确认或直接 --execute 执行）")
    args = parser.parse_args()

    driver = get_driver()
    try:
        with driver.session() as session:
            dry_result = run_dry_run(session)
            if args.execute:
                run_execute(session, dry_result)
            elif not args.dry_run:
                logger.info("未传入 --execute，仅执行了 dry-run。确认无误后请使用 --execute 实际写入。")
    finally:
        driver.close()


if __name__ == "__main__":
    main()
