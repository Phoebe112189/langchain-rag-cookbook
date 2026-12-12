#!/usr/bin/env python3
"""执行方案1：降级包到兼容版本"""
import subprocess
import sys
import json
import os
import time

# #region agent log
log_path = "/Users/phoebewong/Documents/langchainRAG/.cursor/debug.log"
def log_debug(data):
    try:
        with open(log_path, "a", encoding='utf-8') as f:
            json.dump({**data, "timestamp": int(time.time() * 1000)}, f, ensure_ascii=False)
            f.write("\n")
    except Exception as e:
        print(f"日志写入失败: {e}")
# #endregion

results = {
    "hypothesisId": "fix_deps",
    "location": "apply_fix_solution1.py",
    "sessionId": "debug-session",
    "runId": "fix-run"
}

VENV_PYTHON = "/Users/phoebewong/Documents/langchainRAG/.venv/bin/python"

log_debug({**results, "message": "开始执行方案1：降级包版本", "data": {}})

# 假设1: 记录修复前的版本
try:
    result = subprocess.run(
        [VENV_PYTHON, "-m", "pip", "show", "langchain-core", "langgraph-cli"],
        capture_output=True,
        text=True,
        timeout=10
    )
    log_debug({**results, "message": "修复前的版本信息", "data": {
        "stdout": result.stdout,
        "stderr": result.stderr
    }})
except Exception as e:
    log_debug({**results, "message": "获取修复前版本失败", "data": {"error": str(e)}})

# 假设2: 执行降级命令1 - langgraph-cli
log_debug({**results, "message": "开始降级langgraph-cli", "data": {}})
try:
    result = subprocess.run(
        [VENV_PYTHON, "-m", "pip", "install", "langgraph-cli[inmem]==0.3.3", "--force-reinstall"],
        capture_output=True,
        text=True,
        timeout=300
    )
    log_debug({**results, "message": "langgraph-cli降级结果", "data": {
        "returncode": result.returncode,
        "stdout": result.stdout[-500:] if len(result.stdout) > 500 else result.stdout,
        "stderr": result.stderr[-500:] if len(result.stderr) > 500 else result.stderr
    }})
    if result.returncode != 0:
        print(f"警告: langgraph-cli降级返回码: {result.returncode}")
except Exception as e:
    log_debug({**results, "message": "langgraph-cli降级失败", "data": {"error": str(e)}})
    print(f"错误: {e}")

# 假设3: 执行降级命令2 - langchain-core
log_debug({**results, "message": "开始降级langchain-core", "data": {}})
try:
    result = subprocess.run(
        [VENV_PYTHON, "-m", "pip", "install", "langchain-core==0.3.68", "--force-reinstall"],
        capture_output=True,
        text=True,
        timeout=300
    )
    log_debug({**results, "message": "langchain-core降级结果", "data": {
        "returncode": result.returncode,
        "stdout": result.stdout[-500:] if len(result.stdout) > 500 else result.stdout,
        "stderr": result.stderr[-500:] if len(result.stderr) > 500 else result.stderr
    }})
    if result.returncode != 0:
        print(f"警告: langchain-core降级返回码: {result.returncode}")
except Exception as e:
    log_debug({**results, "message": "langchain-core降级失败", "data": {"error": str(e)}})
    print(f"错误: {e}")

# 假设4: 验证修复后的版本
log_debug({**results, "message": "验证修复后的版本", "data": {}})
try:
    result = subprocess.run(
        [VENV_PYTHON, "-m", "pip", "show", "langchain-core", "langgraph-cli"],
        capture_output=True,
        text=True,
        timeout=10
    )
    log_debug({**results, "message": "修复后的版本信息", "data": {
        "stdout": result.stdout,
        "stderr": result.stderr
    }})
    print("\n修复后的版本信息:")
    print(result.stdout)
except Exception as e:
    log_debug({**results, "message": "获取修复后版本失败", "data": {"error": str(e)}})

log_debug({**results, "message": "方案1执行完成", "data": {}})
print("\n方案1执行完成！请检查上面的输出确认版本是否正确。")
