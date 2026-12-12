#!/bin/bash
# 不使用代理安装依赖的脚本

cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook

echo "正在禁用代理并安装依赖..."

# 方法1: 通过环境变量禁用所有代理
export HTTP_PROXY=""
export HTTPS_PROXY=""
export http_proxy=""
export https_proxy=""
export NO_PROXY="*"

# 使用pip安装，并明确指定不使用代理
pip install --proxy="" -r requirements.txt

echo "安装完成！"
