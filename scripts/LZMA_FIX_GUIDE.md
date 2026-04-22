# 🔧 _lzma 模块缺失问题修复指南

## 问题原因

`No module named '_lzma'` 错误通常发生在：
- Python 通过 pyenv 编译时缺少 xz 库支持
- macOS 系统上，Python 需要链接到 xz 库才能支持 lzma 压缩

## 🔍 问题确认

你的环境：
- Python 版本：3.11.9（通过 pyenv 安装）
- 错误：`ModuleNotFoundError: No module named '_lzma'`

## ✅ 解决方案

### 方案1：重新编译 Python（推荐）

这是最彻底的解决方案，确保 Python 完整支持所有标准库。

```bash
# 1. 安装 xz 库
brew install xz

# 2. 设置环境变量
export LDFLAGS="-L$(brew --prefix xz)/lib $LDFLAGS"
export CPPFLAGS="-I$(brew --prefix xz)/include $CPPFLAGS"

# 3. 重新编译 Python（替换为你的版本）
pyenv install --force 3.11.9

# 4. 重新安装依赖
pip install --upgrade --force-reinstall ragas datasets
```

**或者使用自动脚本：**
```bash
./scripts/fix_lzma_quick.sh
```

### 方案2：使用 conda/miniconda

如果你有 conda 环境，conda 的 Python 通常包含完整的 lzma 支持：

```bash
# 创建新的 conda 环境
conda create -n rag_eval python=3.11
conda activate rag_eval

# 安装依赖
pip install ragas datasets
```

### 方案3：使用系统 Python（临时方案）

macOS 系统 Python 通常包含 lzma 支持：

```bash
# 使用系统 Python 创建虚拟环境
/usr/bin/python3 -m venv .venv_system
source .venv_system/bin/activate

# 安装依赖
pip install ragas datasets
```

**注意：** 系统 Python 可能版本较旧，不推荐用于生产环境。

### 方案4：降级或跳过 lzma（不推荐）

如果以上方案都不可行，可以尝试安装不依赖 lzma 的替代包，但这可能影响功能。

## 🚀 快速修复

运行自动修复脚本：

```bash
cd /Users/phoebewong/Documents/langchainRAG/langchain-rag-cookbook
./scripts/fix_lzma_quick.sh
```

## ✅ 验证修复

修复后，运行以下命令验证：

```bash
# 测试 lzma 模块
python3 -c "import lzma; print('✅ lzma 模块可用')"

# 运行完整测试
python3 scripts/quick_test_eval.py
```

## 📋 常见问题

### Q1: 重新编译 Python 需要多长时间？

A: 通常需要 5-15 分钟，取决于你的机器性能。

### Q2: 重新编译会影响现有项目吗？

A: 不会。pyenv 会重新编译相同版本的 Python，但不会影响已安装的包。你可能需要重新安装一些包。

### Q3: 可以使用其他 Python 版本吗？

A: 可以。如果你有其他 Python 版本（如 3.12），可以切换到那个版本：

```bash
pyenv install 3.12.0
pyenv local 3.12.0
python3 -m venv .venv
source .venv/bin/activate
pip install ragas datasets
```

### Q4: 为什么需要 lzma？

A: `ragas` 和 `datasets` 库在处理压缩数据时需要 lzma 支持。这是 Python 标准库的一部分，但需要编译时支持。

## 🔗 相关资源

- [pyenv 文档](https://github.com/pyenv/pyenv)
- [Python lzma 模块文档](https://docs.python.org/3/library/lzma.html)
- [Homebrew xz 包](https://formulae.brew.sh/formula/xz)

