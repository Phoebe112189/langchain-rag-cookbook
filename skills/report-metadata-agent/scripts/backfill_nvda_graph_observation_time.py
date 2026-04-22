#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
from dataclasses import dataclass
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
import urllib.request
import urllib.error


@dataclass
class TemporalInference:
    publish_date_iso: Optional[str]
    observation_start: Optional[str]
    observation_end: Optional[str]
    valid_thru: Optional[str]
    time_rule_id: str
    time_evidence_level: str
    time_confidence: float
    time_evidence_snippet: str
    reason: str


MONTH_MAP = {
    "jan": 1, "january": 1,
    "feb": 2, "february": 2,
    "mar": 3, "march": 3,
    "apr": 4, "april": 4,
    "may": 5,
    "jun": 6, "june": 6,
    "jul": 7, "july": 7,
    "aug": 8, "august": 8,
    "sep": 9, "sept": 9, "september": 9,
    "oct": 10, "october": 10,
    "nov": 11, "november": 11,
    "dec": 12, "december": 12,
}


def load_env(path: Path) -> Dict[str, str]:
    raw = path.read_text(encoding="utf-8", errors="ignore")
    d: Dict[str, str] = {}
    for ln in raw.splitlines():
        s = ln.strip()
        if not s or s.startswith("#") or "=" not in s:
            continue
        k, v = s.split("=", 1)
        d[k.strip()] = v.strip().strip('"').strip("'")
    return d


def run_sql(project_ref: str, token: str, sql: str) -> Any:
    url = f"https://api.supabase.com/v1/projects/{project_ref}/database/query"
    payload = json.dumps({"query": sql}, ensure_ascii=False)
    r = subprocess.run(
        [
            "curl", "-sS", "-X", "POST", url,
            "-H", f"Authorization: Bearer {token}",
            "-H", "Content-Type: application/json",
            "-d", payload,
        ],
        capture_output=True,
        text=True,
    )
    if r.returncode != 0:
        raise RuntimeError(r.stderr[:500])
    body = r.stdout.strip()
    parsed = json.loads(body)
    if isinstance(parsed, dict) and parsed.get("message"):
        raise RuntimeError(str(parsed.get("message")))
    return parsed


def sql_quote(v: Any) -> str:
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    return "'" + str(v).replace("'", "''") + "'"


def _safe_date(y: int, m: int, d: int) -> Optional[str]:
    try:
        return date(y, m, d).isoformat()
    except Exception:
        return None


def _end_of_month(y: int, m: int) -> str:
    if m == 12:
        return date(y, 12, 31).isoformat()
    return (date(y, m + 1, 1) - timedelta(days=1)).isoformat()


def _to_unix_day_end_utc(d_iso: str) -> int:
    dt = datetime.strptime(d_iso, "%Y-%m-%d").replace(tzinfo=timezone.utc)
    return int(dt.timestamp())


def classify_doc_type(text: str, src: str, existing: str) -> str:
    t = f"{existing}\n{src}\n{text[:2500]}".lower()

    score = {
        "EARNINGS_REPORT": 0,
        "MACRO_DATA": 0,
        "NEWS_EVENT": 0,
        "FORECAST_RESEARCH": 0,
        "POLICY_REGULATION": 0,
        "EXPERT_CALL": 0,
        "ALT_DATA": 0,
        "RESTATEMENT_REVISION": 0,
    }

    if re.search(r"\b(q[1-4]|fy\d{2,4}|earnings|results|guidance|eps|revenue)\b", t):
        score["EARNINGS_REPORT"] += 2
    if re.search(r"\b(cpi|ppi|gdp|nfp|pmi|fed|ecb|pboc|inflation|rate cut)\b", t):
        score["MACRO_DATA"] += 2
    if re.search(r"\b(announced|reported|resignation|acquisition|filed)\b", t):
        score["NEWS_EVENT"] += 2
    if re.search(r"\b(target price|forecast|estimate|base case|bull case|\d{4}e)\b", t):
        score["FORECAST_RESEARCH"] += 2
    if re.search(r"\b(effective from|regulation|policy|tariff|rule)\b", t):
        score["POLICY_REGULATION"] += 2
    if re.search(r"\b(expert call|channel check|meeting notes|transcript)\b", t):
        score["EXPERT_CALL"] += 2
    if re.search(r"\b(satellite|scrape|high[- ]frequency|geofence|foot traffic)\b", t):
        score["ALT_DATA"] += 2
    if re.search(r"\b(revised|restated|correction|updated estimate)\b", t):
        score["RESTATEMENT_REVISION"] += 2

    best = max(score.items(), key=lambda kv: kv[1])
    return best[0] if best[1] > 0 else (existing or "UNKNOWN")


def extract_publish_date(src: str, text: str) -> Tuple[Optional[str], str]:
    blobs = [src or "", text[:2500] or ""]

    for b in blobs:
        m = re.search(r"(?<!\d)(20\d{2})[-_/\.](\d{1,2})[-_/\.](\d{1,2})(?!\d)", b)
        if m:
            d = _safe_date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
            if d:
                return d, m.group(0)

        m = re.search(r"(?<!\d)(20\d{2})(\d{2})(\d{2})(?!\d)", b)
        if m:
            d = _safe_date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
            if d:
                return d, m.group(0)

        m = re.search(r"(?<!\d)(20\d{2})年\s*(\d{1,2})月\s*(\d{1,2})日", b)
        if m:
            d = _safe_date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
            if d:
                return d, m.group(0)

        m = re.search(r"\b([A-Za-z]{3,9})\s+(\d{1,2}),?\s+(20\d{2})\b", b)
        if m:
            mon = MONTH_MAP.get(m.group(1).lower())
            if mon:
                d = _safe_date(int(m.group(3)), mon, int(m.group(2)))
                if d:
                    return d, m.group(0)

        m = re.search(r"\b(\d{1,2})\s+([A-Za-z]{3,9})\s+(20\d{2})\b", b)
        if m:
            mon = MONTH_MAP.get(m.group(2).lower())
            if mon:
                d = _safe_date(int(m.group(3)), mon, int(m.group(1)))
                if d:
                    return d, m.group(0)

    return None, ""


def derive_l2(doc_type: str, publish_date: Optional[str], text: str) -> Optional[TemporalInference]:
    sample = text[:3000]

    m = re.search(r"\b(20\d{2})\s*Q([1-4])\b|\bQ([1-4])\s*(20\d{2})\b", sample, flags=re.IGNORECASE)
    if m:
        year = int(m.group(1) or m.group(4))
        q = int(m.group(2) or m.group(3))
        start_month = (q - 1) * 3 + 1
        obs_start = _safe_date(year, start_month, 1)
        obs_end = _end_of_month(year, start_month + 2)
        return TemporalInference(
            publish_date_iso=publish_date,
            observation_start=obs_start,
            observation_end=obs_end,
            valid_thru=None,
            time_rule_id="QTR_MAP_V1",
            time_evidence_level="L2_pattern_inferred",
            time_confidence=0.88,
            time_evidence_snippet=m.group(0),
            reason="Quarter marker mapped to natural quarter window",
        )

    m = re.search(r"\bFY\s*(20\d{2}|\d{2})\b|\b(20\d{2})\s*(full year|全年)\b", sample, flags=re.IGNORECASE)
    if m:
        yraw = m.group(1) or m.group(2)
        year = int(yraw)
        if year < 100:
            year += 2000
        return TemporalInference(
            publish_date_iso=publish_date,
            observation_start=f"{year:04d}-01-01",
            observation_end=f"{year:04d}-12-31",
            valid_thru=None,
            time_rule_id="FY_YEAR_MAP_V1",
            time_evidence_level="L2_pattern_inferred",
            time_confidence=0.84,
            time_evidence_snippet=m.group(0),
            reason="Fiscal year marker mapped to annual window (natural year fallback)",
        )

    m = re.search(r"\b(20\d{2})[-/\.](0[1-9]|1[0-2])\b|\b([A-Za-z]{3,9})\s+(20\d{2})\b", sample)
    if m:
        if m.group(1) and m.group(2):
            year = int(m.group(1))
            month = int(m.group(2))
            matched = m.group(0)
        else:
            month = MONTH_MAP.get((m.group(3) or "").lower(), 0)
            year = int(m.group(4)) if m.group(4) else 0
            matched = m.group(0)
        if year and month:
            return TemporalInference(
                publish_date_iso=publish_date,
                observation_start=f"{year:04d}-{month:02d}-01",
                observation_end=_end_of_month(year, month),
                valid_thru=None,
                time_rule_id="MONTH_MAP_V1",
                time_evidence_level="L2_pattern_inferred",
                time_confidence=0.80,
                time_evidence_snippet=matched,
                reason="Month marker mapped to monthly observation window",
            )

    m = re.search(r"\beffective\s+from\s+((?:20\d{2})[-_/\.](?:\d{1,2})[-_/\.](?:\d{1,2}))", sample, flags=re.IGNORECASE)
    if m:
        dd, _ = extract_publish_date(m.group(1), "")
        if dd:
            return TemporalInference(
                publish_date_iso=publish_date,
                observation_start=dd,
                observation_end=dd,
                valid_thru=None,
                time_rule_id="POLICY_EFFECTIVE_V1",
                time_evidence_level="L2_pattern_inferred",
                time_confidence=0.90,
                time_evidence_snippet=m.group(0),
                reason="Policy effective date used as observation point",
            )

    if re.search(r"\b(next\s+12\s+months|未来12个月)\b", sample, flags=re.IGNORECASE) and publish_date:
        start_dt = datetime.strptime(publish_date, "%Y-%m-%d").date()
        end_dt = start_dt + timedelta(days=365)
        end_iso = end_dt.isoformat()
        return TemporalInference(
            publish_date_iso=publish_date,
            observation_start=publish_date,
            observation_end=end_iso,
            valid_thru=end_iso,
            time_rule_id="FORECAST_12M_V1",
            time_evidence_level="L2_pattern_inferred",
            time_confidence=0.83,
            time_evidence_snippet="next 12 months",
            reason="Forecast window inferred from phrase",
        )

    if doc_type in {"NEWS_EVENT", "POLICY_REGULATION"} and publish_date:
        return TemporalInference(
            publish_date_iso=publish_date,
            observation_start=publish_date,
            observation_end=publish_date,
            valid_thru=None,
            time_rule_id="EVENT_DAY_V1",
            time_evidence_level="L2_pattern_inferred",
            time_confidence=0.78,
            time_evidence_snippet="publish-date-fallback",
            reason="Event/news fallback uses publish day as observation point",
        )

    return None


def llm_infer_with_fallback(
    providers: List[Dict[str, str]],
    source: str,
    text: str,
    doc_type: str,
) -> Optional[TemporalInference]:
    sys_prompt = (
        "You are a financial temporal tagger. Return strict JSON only with keys: "
        "publish_date_iso, observation_start, observation_end, valid_thru, "
        "time_rule_id, time_evidence_level, time_confidence, time_evidence_snippet, reason. "
        "Distinguish release date from reporting period. "
        "If uncertain return null values and low confidence."
    )
    user = (
        f"doc_type={doc_type}\n"
        f"source_path={source}\n"
        f"text_head:\n{text[:2600]}\n"
    )
    for p in providers:
        payload = {
            "model": p["model"],
            "temperature": 0,
            "response_format": {"type": "json_object"},
            "messages": [
                {"role": "system", "content": sys_prompt},
                {"role": "user", "content": user},
            ],
        }
        req = urllib.request.Request(
            f"{p['base_url'].rstrip('/')}/chat/completions",
            data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {p['api_key']}",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                res = json.loads(resp.read().decode("utf-8"))
        except Exception:
            continue

        try:
            content = res["choices"][0]["message"]["content"]
            obj = json.loads(content)
            return TemporalInference(
                publish_date_iso=obj.get("publish_date_iso"),
                observation_start=obj.get("observation_start"),
                observation_end=obj.get("observation_end"),
                valid_thru=obj.get("valid_thru"),
                time_rule_id=str(obj.get("time_rule_id") or "LLM_V1"),
                time_evidence_level=str(obj.get("time_evidence_level") or "L3_llm_inferred"),
                time_confidence=float(obj.get("time_confidence") or 0.0),
                time_evidence_snippet=str(obj.get("time_evidence_snippet") or ""),
                reason=str(obj.get("reason") or ""),
            )
        except Exception:
            continue
    return None


def is_valid_iso(d: Optional[str]) -> bool:
    if not d or not isinstance(d, str):
        return False
    try:
        datetime.strptime(d, "%Y-%m-%d")
        return True
    except Exception:
        return False


def main() -> int:
    ap = argparse.ArgumentParser(description="Backfill NVDA graph-linked vector chunks with observation window fields")
    ap.add_argument("--env-file", default=".env")
    ap.add_argument("--collection", default="financial-kb")
    ap.add_argument("--llm-threshold", type=float, default=0.75)
    ap.add_argument("--max-llm-docs", type=int, default=30)
    ap.add_argument("--disable-llm", action="store_true")
    ap.add_argument("--output-report", default="output/nvda_graph_observation_backfill_report.json")
    args = ap.parse_args()

    env = load_env(Path(args.env_file))
    project_ref = env.get("SUPABASE_PROJECT_REF", "").strip()
    token = env.get("SUPABASE_MANAGEMENT_TOKEN", "").strip()
    if not project_ref or not token:
        raise SystemExit("Missing SUPABASE_PROJECT_REF or SUPABASE_MANAGEMENT_TOKEN")

    providers: List[Dict[str, str]] = []
    scnet_key = env.get("SCNET_API_KEY", "").strip()
    if scnet_key:
        providers.append(
            {
                "name": "scnet",
                "api_key": scnet_key,
                "base_url": env.get("SCNET_BASE_URL", "https://api.scnet.cn/api/llm/v1").strip() or "https://api.scnet.cn/api/llm/v1",
                "model": env.get("SCNET_MODEL", "MiniMax-M2.5").strip() or "MiniMax-M2.5",
            }
        )
    deepseek_key = env.get("DEEPSEEK_API_KEY", "").strip()
    if deepseek_key:
        providers.append(
            {
                "name": "deepseek",
                "api_key": deepseek_key,
                "base_url": env.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com/v1").strip() or "https://api.deepseek.com/v1",
                "model": env.get("DEEPSEEK_MODEL", "deepseek-chat").strip() or "deepseek-chat",
            }
        )

    base_sql = f"""
    with col as (
      select uuid from public.langchain_pg_collection where name={sql_quote(args.collection)} limit 1
    ), scope as (
      select
        e.id,
        coalesce(e.cmetadata->>'doc_id_v2','') as doc_id_v2,
        coalesce(e.cmetadata->>'doc_type','') as doc_type,
        coalesce(e.cmetadata->>'source_path', e.cmetadata->>'source','') as source_path,
        coalesce(e.cmetadata->>'publish_date_iso','') as publish_date_iso,
        coalesce(e.cmetadata->>'observation_start','') as observation_start,
        coalesce(e.cmetadata->>'observation_end','') as observation_end,
        e.document,
        coalesce((e.cmetadata->>'start_pos')::int, 0) as start_pos
      from public.langchain_pg_embedding e
      join col on e.collection_id = col.uuid
      where
        upper(coalesce(e.cmetadata->>'primary_ticker',''))='NVDA'
        or exists (select 1 from jsonb_array_elements_text(coalesce(e.cmetadata->'tickers','[]'::jsonb)) t where upper(t.value)='NVDA')
        or exists (select 1 from jsonb_array_elements_text(coalesce(e.cmetadata->'ticker_candidates','[]'::jsonb)) t where upper(t.value)='NVDA')
        or upper(coalesce(e.cmetadata->>'source_path', e.cmetadata->>'source','')) like '%NVDA%'
        or upper(e.document) like '%NVDA%'
        or upper(e.document) like '%NVIDIA%'
    ), docs as (
      select distinct on (doc_id_v2)
        doc_id_v2, doc_type, source_path, publish_date_iso, observation_start, observation_end, document
      from scope
      where doc_id_v2<>''
      order by doc_id_v2, start_pos asc, id asc
    )
    select * from docs;
    """
    docs = run_sql(project_ref, token, base_sql)

    total_docs = len(docs)
    deterministic_filled = 0
    llm_filled = 0
    skipped = 0
    updates: List[Tuple[str, TemporalInference]] = []
    llm_attempted = 0

    for row in docs:
        doc_id_v2 = str(row.get("doc_id_v2") or "").strip()
        if not doc_id_v2:
            skipped += 1
            continue

        existing_publish = str(row.get("publish_date_iso") or "").strip() or None
        existing_obs_start = str(row.get("observation_start") or "").strip() or None
        existing_obs_end = str(row.get("observation_end") or "").strip() or None
        if existing_publish and existing_obs_start and existing_obs_end:
            skipped += 1
            continue

        source = str(row.get("source_path") or "")
        text = str(row.get("document") or "")
        existing_doc_type = str(row.get("doc_type") or "")
        doc_type = classify_doc_type(text=text, src=source, existing=existing_doc_type)

        publish_date, evidence = extract_publish_date(source, text)
        publish_effective = existing_publish or publish_date

        infer = derive_l2(doc_type=doc_type, publish_date=publish_effective, text=text)
        if infer and is_valid_iso(infer.observation_start) and is_valid_iso(infer.observation_end):
            updates.append((doc_id_v2, infer))
            deterministic_filled += 1
            continue

        if args.disable_llm or (not providers) or llm_attempted >= args.max_llm_docs:
            skipped += 1
            continue

        llm_attempted += 1
        llm_res = llm_infer_with_fallback(
            providers=providers,
            source=source,
            text=text,
            doc_type=doc_type,
        )
        if not llm_res:
            skipped += 1
            continue

        if llm_res.publish_date_iso is None:
            llm_res.publish_date_iso = publish_effective

        if (
            llm_res.time_confidence >= args.llm_threshold
            and is_valid_iso(llm_res.observation_start)
            and is_valid_iso(llm_res.observation_end)
        ):
            updates.append((doc_id_v2, llm_res))
            llm_filled += 1
        else:
            skipped += 1

    if updates:
        values = []
        for did, inf in updates:
            obs_ts = _to_unix_day_end_utc(inf.observation_end) if is_valid_iso(inf.observation_end) else None
            values.append(
                "(" + ",".join([
                    sql_quote(did),
                    sql_quote(inf.publish_date_iso),
                    sql_quote(inf.observation_start),
                    sql_quote(inf.observation_end),
                    sql_quote(inf.valid_thru),
                    sql_quote(obs_ts),
                    sql_quote(inf.time_rule_id),
                    sql_quote(inf.time_evidence_level),
                    sql_quote(round(float(inf.time_confidence), 4)),
                    sql_quote(inf.time_evidence_snippet[:400]),
                    sql_quote(inf.reason[:500]),
                ]) + ")"
            )

        sql = f"""
        with patch(
          doc_id_v2, publish_date_iso, observation_start, observation_end, valid_thru,
          observation_time, time_rule_id, time_evidence_level, time_confidence,
          time_evidence_snippet, time_reason
        ) as (
          values {", ".join(values)}
        )
        update public.langchain_pg_embedding e
        set cmetadata =
          jsonb_set(
            jsonb_set(
              jsonb_set(
                jsonb_set(
                  jsonb_set(
                    jsonb_set(
                      jsonb_set(
                        jsonb_set(
                          jsonb_set(
                            jsonb_set(coalesce(e.cmetadata,'{{}}'::jsonb),
                              '{{publish_date_iso}}', to_jsonb(coalesce(nullif(e.cmetadata->>'publish_date_iso',''), p.publish_date_iso)), true
                            ),
                            '{{observation_start}}', to_jsonb(coalesce(nullif(e.cmetadata->>'observation_start',''), p.observation_start)), true
                          ),
                          '{{observation_end}}', to_jsonb(coalesce(nullif(e.cmetadata->>'observation_end',''), p.observation_end)), true
                        ),
                        '{{valid_thru}}', to_jsonb(coalesce(nullif(e.cmetadata->>'valid_thru',''), p.valid_thru)), true
                      ),
                      '{{observation_time}}', to_jsonb(coalesce(nullif(e.cmetadata->>'observation_time','')::bigint, p.observation_time::bigint)), true
                    ),
                    '{{time_rule_id}}', to_jsonb(p.time_rule_id), true
                  ),
                  '{{time_evidence_level}}', to_jsonb(p.time_evidence_level), true
                ),
                '{{time_confidence}}', to_jsonb(p.time_confidence), true
              ),
              '{{time_evidence_snippet}}', to_jsonb(p.time_evidence_snippet), true
            ),
            '{{time_reason}}', to_jsonb(p.time_reason), true
          )
        from patch p
        where coalesce(e.cmetadata->>'doc_id_v2','') = p.doc_id_v2;
        """
        run_sql(project_ref, token, sql)

    audit = run_sql(project_ref, token, f"""
    with col as (
      select uuid from public.langchain_pg_collection where name={sql_quote(args.collection)} limit 1
    ), scope as (
      select e.cmetadata, e.document
      from public.langchain_pg_embedding e
      join col on e.collection_id = col.uuid
      where
        upper(coalesce(e.cmetadata->>'primary_ticker',''))='NVDA'
        or exists (select 1 from jsonb_array_elements_text(coalesce(e.cmetadata->'tickers','[]'::jsonb)) t where upper(t.value)='NVDA')
        or exists (select 1 from jsonb_array_elements_text(coalesce(e.cmetadata->'ticker_candidates','[]'::jsonb)) t where upper(t.value)='NVDA')
        or upper(coalesce(e.cmetadata->>'source_path', e.cmetadata->>'source','')) like '%NVDA%'
        or upper(e.document) like '%NVDA%'
        or upper(e.document) like '%NVIDIA%'
    )
    select
      count(*) as total_chunks,
      count(*) filter (where coalesce(cmetadata->>'publish_date_iso','')<>'') as with_publish_date,
      count(*) filter (where coalesce(cmetadata->>'observation_start','')<>'') as with_observation_start,
      count(*) filter (where coalesce(cmetadata->>'observation_end','')<>'') as with_observation_end,
      count(*) filter (where coalesce(cmetadata->>'observation_time','')<>'') as with_observation_time,
      count(*) filter (where coalesce(cmetadata->>'time_evidence_level','')<>'') as with_evidence_level
    from scope;
    """)[0]

    report = {
        "collection": args.collection,
        "total_docs_in_scope": total_docs,
        "updates_applied_docs": len(updates),
        "deterministic_filled_docs": deterministic_filled,
        "llm_filled_docs": llm_filled,
        "llm_attempted_docs": llm_attempted,
        "skipped_docs": skipped,
        "audit": audit,
    }

    out = Path(args.output_report)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
