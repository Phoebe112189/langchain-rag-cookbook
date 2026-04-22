#!/usr/bin/env python3
"""检查依赖冲突问题"""
import subprocess
import sys
import json
import os

# #region agent log
log_path = "/Users/phoebewong/Documents/langchainRAG/.cursor/debug.log"
def log_debug(data):
    try:
        with open(log_path, "a", encoding='utf-8') as f:
            json.dump({**data, "timestamp": int(__import__('time').time() * 1000)}, f, ensure_ascii=False)
            f.write("\n")
    except Exception as e:
        print(f"日志写入失败: {e}")
# #endregion

results = {
    "hypothesisId": "dep_conflict",
    "location": "check_dependency_conflicts.py",
    "sessionId": "debug-session",
    "runId": "run1"
}

log_debug({**results, "message": "开始检查依赖冲突", "data": {}})

# 假设1: 检查当前安装的langchain-core版本
try:
    result = subprocess.run(
        [sys.executable, "-m", "pip", "show", "langchain-core"],
        capture_output=True,
        text=True,
        timeout=10
    )
    log_debug({**results, "message": "检查langchain-core版本", "data": {
        "stdout": result.stdout,
        "returncode": result.returncode
    }})
except Exception as e:
    log_debug({**results, "message": "检查langchain-core版本失败", "data": {"error": str(e)}})

# 假设2: 检查所有langchain相关包的版本要求
langchain_packages = [
    "langchain", "langchain-core", "langchain-openai", "langchain-community",
    "langchain-experimental", "langchain-postgres", "langchain-text-splitters",
    "langgraph-cli", "langgraph-api"
]

for pkg in langchain_packages:
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "show", pkg],
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            log_debug({**results, "message": f"检查包: {pkg}", "data": {
                "stdout": result.stdout,
                "package": pkg
            }})
    except Exception as e:
        log_debug({**results, "message": f"检查包失败: {pkg}", "data": {"error": str(e)}})

# 假设3: 检查pip的依赖解析器能否检测到冲突
try:
    result = subprocess.run(
        [sys.executable, "-m", "pip", "check"],
        capture_output=True,
        text=True,
        timeout=10
    )
    log_debug({**results, "message": "运行pip check", "data": {
        "stdout": result.stdout,
        "stderr": result.stderr,
        "returncode": result.returncode
    }})
except Exception as e:
    log_debug({**results, "message": "运行pip check失败", "data": {"error": str(e)}})

print("依赖冲突检查完成，日志已写入:", log_path)
