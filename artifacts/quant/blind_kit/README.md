# 出题环境说明

这个目录是给**第三方模型/第三方人**出盲测题用的，只有三样东西：

| 文件 | 用途 |
|---|---|
| `blind_set_handoff.md` | 出题说明：题型配额、可查指标、单位坑、JSON 格式、自检清单 |
| `quant_structured.db` | 结构化数据库只读副本（19 表 / 75,705 行 / 25MB） |
| `schema.sql` | 建表语句，方便写 SQL 时核对列名与类型 |

**这里没有的东西，是故意没有的**：仓库代码、规划器、既有题集、历史跑分、评估报告。请不要向出题方补充这些内容，否则这套题就作废了。

## 打开数据库（只读）

用任何 SQLite 客户端，或者 Python 标准库：

```python
import sqlite3
con = sqlite3.connect("file:quant_structured.db?mode=ro", uri=True)
```

命令行：

```bash
sqlite3 "file:quant_structured.db?mode=ro" "SELECT COUNT(*) FROM security_master;"
```

## 数据完整性

`quant_structured.db` 的 SHA-256 应为：

```
93744e6893183ec6cc28280f2da6bc96df84b1203ef176f28058f9097f8689ea
```

Windows 上核对：

```powershell
Get-FileHash .\quant_structured.db -Algorithm SHA256
```

不一致就不要用这份库，参考值会整体漂移。

## 交付物

出一个 JSON 文件，命名建议 `blind_set_third.json`，格式见 `blind_set_handoff.md` 第 6 节。交付前把文档末尾的 7 条自检过一遍。
