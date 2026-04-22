#!/bin/bash
# 快速修复 _lzma 问题 - 自动执行方案1

echo "============================================================"
echo "🔧 快速修复 _lzma 模块缺失"
echo "============================================================"
echo ""

# 检查 Homebrew
if ! command -v brew &> /dev/null; then
    echo "❌ 未找到 Homebrew，请先安装："
    echo "   /bin/bash -c \"\$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)\""
    exit 1
fi

# 检查 pyenv
if ! command -v pyenv &> /dev/null; then
    echo "❌ 未找到 pyenv"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | awk '{print $2}')
echo "当前 Python 版本: $PYTHON_VERSION"
echo ""

# 步骤1：安装 xz
echo "步骤 1/3: 安装 xz 库..."
if brew list xz &> /dev/null; then
    echo "✅ xz 已安装"
else
    echo "正在安装 xz..."
    brew install xz
    if [ $? -ne 0 ]; then
        echo "❌ xz 安装失败"
        exit 1
    fi
fi

# 步骤2：设置环境变量并重新编译
echo ""
echo "步骤 2/3: 重新编译 Python（这可能需要几分钟）..."
export LDFLAGS="-L$(brew --prefix xz)/lib $LDFLAGS"
export CPPFLAGS="-I$(brew --prefix xz)/include $CPPFLAGS"

echo "正在重新编译 Python $PYTHON_VERSION..."
pyenv install --force $PYTHON_VERSION

if [ $? -ne 0 ]; then
    echo "❌ Python 重新编译失败"
    echo "请手动执行："
    echo "  export LDFLAGS=\"-L\$(brew --prefix xz)/lib \$LDFLAGS\""
    echo "  export CPPFLAGS=\"-I\$(brew --prefix xz)/include \$CPPFLAGS\""
    echo "  pyenv install --force $PYTHON_VERSION"
    exit 1
fi

# 步骤3：重新安装依赖
echo ""
echo "步骤 3/3: 重新安装 ragas 和 datasets..."
pip install --upgrade --force-reinstall ragas datasets

if [ $? -eq 0 ]; then
    echo ""
    echo "✅ 修复完成！"
    echo ""
    echo "验证："
    echo "  python3 -c 'import lzma; print(\"✅ lzma 模块可用\")'"
    echo "  python3 scripts/quick_test_eval.py"
else
    echo "❌ 依赖安装失败"
    exit 1
fi

