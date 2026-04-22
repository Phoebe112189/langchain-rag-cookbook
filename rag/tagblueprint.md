多源并发抓取：利用 pandas.read_html 同时从 Wikipedia 的标普 500 和纳指 100 页面获取表格数据。

去重与标准化：由于像 AMZN 这样的巨头同时存在于两个指数中，脚本会自动去重并统一格式（如将纳斯达克的 Symbol 统一命名为 Ticker）。

GICS 映射集成：直接从 Wikipedia 表格中提取 GICS Sector 字段，实现自动化的行业分类。

别名注入：将你之前处理过的 SNDK -> WDC 等投研纠偏逻辑作为“补丁”强制注入生成的 JSON。