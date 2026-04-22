#!/bin/bash
# 修复pip代理问题的脚本

echo "=== 诊断pip代理配置 ==="

# 检查环境变量
echo "1. 检查环境变量中的代理设置："
env | grep -i proxy || echo "   未发现代理环境变量"

# 检查pip配置
echo ""
echo "2. 检查pip配置："
python3 -m pip config list 2>&1 | grep -i proxy || echo "   未在pip配置中发现代理设置"

# 检查系统代理设置
echo ""
echo "3. 检查系统代理设置："
if command -v networksetup >/dev/null 2>&1; then
    networksetup -getwebproxy "Wi-Fi" 2>/dev/null || networksetup -getwebproxy "以太网" 2>/dev/null || echo "   无法获取系统代理设置"
fi

echo ""
echo "=== 解决方案 ==="
echo "方案1: 临时禁用代理安装（推荐）"
echo "  cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook"
echo "  pip install --no-proxy -r requirements.txt"
echo ""
echo "方案2: 使用国内镜像源（如果在中国）"
echo "  pip install -i https://pypi.tuna.tsinghua.edu.cn/simple -r requirements.txt"
echo ""
echo "方案3: 配置pip不使用代理"
echo "  python3 -m pip config unset global.proxy"
echo ""
echo "方案4: 如果确实需要代理，检查并修复代理设置"
