#!/bin/bash
# 修复 _lzma 模块缺失问题

echo "============================================================"
echo "🔧 修复 _lzma 模块缺失问题"
echo "============================================================"
echo ""

# 检查是否使用 pyenv
if [ -n "$PYENV_ROOT" ] || command -v pyenv &> /dev/null; then
    echo "✅ 检测到 pyenv"
    PYTHON_VERSION=$(python3 --version | awk '{print $2}')
    echo "当前 Python 版本: $PYTHON_VERSION"
    echo ""
    
    # 方案1：安装 xz 库并重新编译 Python
    echo "方案1：安装 xz 库并重新编译 Python（推荐）"
    echo "----------------------------------------"
    echo "步骤："
    echo "  1. 安装 xz 库："
    echo "     brew install xz"
    echo ""
    echo "  2. 设置环境变量并重新编译："
    echo "     export LDFLAGS=\"-L\$(brew --prefix xz)/lib \$LDFLAGS\""
    echo "     export CPPFLAGS=\"-I\$(brew --prefix xz)/include \$CPPFLAGS\""
    echo "     pyenv install --force $PYTHON_VERSION"
    echo ""
    echo "  3. 重新安装依赖："
    echo "     pip install --upgrade --force-reinstall ragas datasets"
    echo ""
    
    # 方案2：使用 conda（如果可用）
    echo ""
    echo "方案2：使用 conda/miniconda（如果已安装）"
    echo "----------------------------------------"
    echo "conda 通常包含完整的 Python 支持，包括 lzma"
    echo ""
    
    # 方案3：降级或使用替代方案
    echo ""
    echo "方案3：使用系统 Python（如果可用）"
    echo "----------------------------------------"
    SYSTEM_PYTHON=$(/usr/bin/python3 --version 2>/dev/null)
    if [ $? -eq 0 ]; then
        echo "系统 Python: $SYSTEM_PYTHON"
        echo "可以尝试使用系统 Python："
        echo "  /usr/bin/python3 -m venv .venv_system"
        echo "  source .venv_system/bin/activate"
        echo "  pip install ragas datasets"
    else
        echo "未找到系统 Python"
    fi
    
else
    echo "未检测到 pyenv，可能是其他问题"
    echo "请检查 Python 安装"
fi

echo ""
echo "============================================================"
echo "💡 快速修复命令（方案1）"
echo "============================================================"
echo ""
echo "# 1. 安装 xz 库"
echo "brew install xz"
echo ""
echo "# 2. 重新编译 Python（替换 YOUR_PYTHON_VERSION）"
echo "export LDFLAGS=\"-L\$(brew --prefix xz)/lib \$LDFLAGS\""
echo "export CPPFLAGS=\"-I\$(brew --prefix xz)/include \$CPPFLAGS\""
echo "pyenv install --force 3.11.9"
echo ""
echo "# 3. 重新安装依赖"
echo "pip install --upgrade --force-reinstall ragas datasets"
echo ""

