#!/usr/bin/env python3
"""诊断pip代理配置问题"""
import os
import json
import subprocess
import sys
from pathlib import Path

# #region agent log
log_path = "/Users/phoebewong/Documents/langchainRAG/.cursor/debug.log"
def log_debug(data):
    with open(log_path, "a") as f:
        json.dump({**data, "timestamp": int(os.times().elapsed * 1000)}, f, ensure_ascii=False)
        f.write("\n")
# #endregion

results = {
    "hypothesisId": "proxy_config",
    "location": "diagnose_pip_proxy.py",
    "sessionId": "debug-session",
    "runId": "run1"
}

# 假设1: 环境变量中的代理配置
log_debug({**results, "message": "检查环境变量代理配置", "data": {
    "HTTP_PROXY": os.environ.get("HTTP_PROXY", "未设置"),
    "HTTPS_PROXY": os.environ.get("HTTPS_PROXY", "未设置"),
    "http_proxy": os.environ.get("http_proxy", "未设置"),
    "https_proxy": os.environ.get("https_proxy", "未设置"),
    "NO_PROXY": os.environ.get("NO_PROXY", "未设置"),
}})

# 假设2: pip配置文件中的代理设置
pip_configs = []
config_locations = [
    Path.home() / ".pip" / "pip.conf",
    Path.home() / ".config" / "pip" / "pip.conf",
    Path("/etc/pip.conf"),
    Path("/etc/xdg/pip/pip.conf"),
]

for config_path in config_locations:
    if config_path.exists():
        try:
            content = config_path.read_text()
            pip_configs.append({"path": str(config_path), "content": content})
            log_debug({**results, "message": f"找到pip配置文件: {config_path}", "data": {"content": content}})
        except Exception as e:
            log_debug({**results, "message": f"读取pip配置文件失败: {config_path}", "data": {"error": str(e)}})
    else:
        log_debug({**results, "message": f"pip配置文件不存在: {config_path}"})

if not pip_configs:
    log_debug({**results, "message": "未找到任何pip配置文件"})

# 假设3: 虚拟环境中的配置
venv_path = Path(__file__).parent / "venv"
if venv_path.exists():
    log_debug({**results, "message": "虚拟环境存在", "data": {"path": str(venv_path)}})
    venv_pip_conf = venv_path / "pip.conf"
    if venv_pip_conf.exists():
        log_debug({**results, "message": "虚拟环境中有pip.conf", "data": {"content": venv_pip_conf.read_text()}})
else:
    log_debug({**results, "message": "虚拟环境不存在"})

# 假设4: 检查pip实际的配置
try:
    pip_config_output = subprocess.run(
        [sys.executable, "-m", "pip", "config", "list"],
        capture_output=True,
        text=True,
        timeout=10
    )
    log_debug({**results, "message": "pip config list输出", "data": {
        "stdout": pip_config_output.stdout,
        "stderr": pip_config_output.stderr,
        "returncode": pip_config_output.returncode
    }})
except Exception as e:
    log_debug({**results, "message": "执行pip config list失败", "data": {"error": str(e)}})

# 假设5: 尝试直接连接PyPI测试
try:
    import urllib.request
    test_url = "https://pypi.org/simple/"
    log_debug({**results, "message": "尝试直接连接PyPI", "data": {"url": test_url}})
    
    # 检查是否有系统代理
    proxy_handler = urllib.request.getproxies()
    log_debug({**results, "message": "系统代理配置", "data": {"proxies": proxy_handler}})
    
    req = urllib.request.Request(test_url)
    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            log_debug({**results, "message": "PyPI连接成功", "data": {"status": response.status}})
    except Exception as e:
        log_debug({**results, "message": "PyPI连接失败", "data": {"error": str(e), "type": type(e).__name__}})
except Exception as e:
    log_debug({**results, "message": "PyPI连接测试异常", "data": {"error": str(e)}})

print("诊断完成，日志已写入:", log_path)
