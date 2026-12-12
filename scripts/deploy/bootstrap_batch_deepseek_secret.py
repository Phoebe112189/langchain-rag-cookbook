#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any, Dict, List

import boto3
from botocore.exceptions import ClientError


DEFAULT_JOB_DEFINITIONS = [
    "evaluation-batch-jobdefs-batch-jobdef-trading",
    "evaluation-batch-jobdefs-batch-jobdef-us",
]
DEFAULT_SECRET_SPECS = [
    ("DEEPSEEK_API_KEY", "/rag-eval/deepseek_api_key"),
    ("NVIDIA_API_KEY", "/rag-eval/nvidia_api_key"),
]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Bootstrap DEEPSEEK_API_KEY into Secrets Manager and Batch job definitions."
    )
    p.add_argument("--region", default="ap-southeast-1")
    p.add_argument("--dotenv", default=".env")
    p.add_argument(
        "--job-definition",
        action="append",
        default=[],
        help="Batch job definition name (repeatable). Defaults to trading+us defs.",
    )
    p.add_argument("--execution-role", default="ecsTaskExecutionRole")
    return p.parse_args()


def _load_key(dotenv_path: Path, key_name: str) -> str:
    env_key = os.getenv(key_name, "").strip()
    if env_key:
        return env_key
    if dotenv_path.exists():
        for line in dotenv_path.read_text(encoding="utf-8", errors="ignore").splitlines():
            s = line.strip()
            if not s or s.startswith("#") or "=" not in s:
                continue
            k, v = s.split("=", 1)
            if k.strip() == key_name and v.strip():
                return v.strip().strip('"').strip("'")
    raise RuntimeError(f"{key_name} not found in env or .env")


def _ensure_secret(sm: Any, name: str, value: str) -> str:
    try:
        resp = sm.describe_secret(SecretId=name)
        arn = resp["ARN"]
        sm.put_secret_value(SecretId=name, SecretString=value)
        return arn
    except ClientError as exc:
        code = (exc.response or {}).get("Error", {}).get("Code", "")
        if code != "ResourceNotFoundException":
            raise
    resp = sm.create_secret(Name=name, SecretString=value)
    return resp["ARN"]


def _ensure_execution_role_secret_policy(iam: Any, role_name: str, secret_arns: List[str]) -> None:
    policy = {
        "Version": "2012-10-17",
        "Statement": [
            {
                "Effect": "Allow",
                "Action": [
                    "secretsmanager:GetSecretValue",
                    "secretsmanager:DescribeSecret",
                ],
                "Resource": secret_arns,
            }
        ],
    }
    iam.put_role_policy(
        RoleName=role_name,
        PolicyName="BatchDeepSeekSecretAccess",
        PolicyDocument=json.dumps(policy),
    )


def _latest_active_job_definition(batch: Any, name: str) -> Dict[str, Any]:
    resp = batch.describe_job_definitions(
        jobDefinitionName=name, status="ACTIVE", maxResults=100
    )
    defs = resp.get("jobDefinitions", [])
    if not defs:
        raise RuntimeError(f"No ACTIVE job definition found: {name}")
    defs.sort(key=lambda x: int(x.get("revision", 0)))
    return defs[-1]


def _register_new_revision_with_secret(
    batch: Any, jd: Dict[str, Any], secret_bindings: List[Dict[str, str]]
) -> Dict[str, Any]:
    cp = dict(jd.get("containerProperties") or {})
    secrets = list(cp.get("secrets") or [])
    existing = {str(sec.get("name")): sec for sec in secrets if isinstance(sec, dict)}
    for binding in secret_bindings:
        name = binding["name"]
        arn = binding["valueFrom"]
        if name in existing:
            existing[name]["valueFrom"] = arn
        else:
            secrets.append({"name": name, "valueFrom": arn})
    cp["secrets"] = secrets

    register_kwargs = {
        "jobDefinitionName": jd["jobDefinitionName"],
        "type": jd["type"],
        "containerProperties": cp,
        "retryStrategy": jd.get("retryStrategy") or {"attempts": 1},
        "propagateTags": bool(jd.get("propagateTags", False)),
        "platformCapabilities": jd.get("platformCapabilities") or ["EC2"],
    }
    # Preserve tags when possible
    tags = jd.get("tags") or {}
    if tags:
        filtered_tags = {
            str(k): str(v)
            for k, v in tags.items()
            if not str(k).lower().startswith("aws:")
        }
        if filtered_tags:
            register_kwargs["tags"] = filtered_tags
    return batch.register_job_definition(**register_kwargs)


def main() -> int:
    args = parse_args()
    region = args.region
    dotenv_path = Path(args.dotenv).resolve()
    secret_arns: List[str] = []
    secret_bindings: List[Dict[str, str]] = []

    sm = boto3.client("secretsmanager", region_name=region)
    iam = boto3.client("iam", region_name=region)
    batch = boto3.client("batch", region_name=region)

    for env_name, secret_name in DEFAULT_SECRET_SPECS:
        key = _load_key(dotenv_path, env_name)
        secret_arn = _ensure_secret(sm, secret_name, key)
        secret_arns.append(secret_arn)
        secret_bindings.append({"name": env_name, "valueFrom": secret_arn})
    _ensure_execution_role_secret_policy(iam, args.execution_role, secret_arns)

    jd_names = args.job_definition or list(DEFAULT_JOB_DEFINITIONS)
    updates: List[Dict[str, Any]] = []
    for name in jd_names:
        latest = _latest_active_job_definition(batch, name)
        registered = _register_new_revision_with_secret(batch, latest, secret_bindings)
        updates.append(
            {
                "job_definition": name,
                "previous_revision": int(latest.get("revision", 0)),
                "new_revision": int(registered.get("revision", 0)),
                "new_arn": registered.get("jobDefinitionArn"),
            }
        )

    print(
        json.dumps(
            {
                "region": region,
                "secret_bindings": secret_bindings,
                "job_definition_updates": updates,
                "execution_role": args.execution_role,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
