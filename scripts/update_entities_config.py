"""
scripts/update_entities_config.py
实现“活的”投研实体库：自动化抓取、合并、清洗并注入专家逻辑。
"""
import os
import json
import pandas as pd
from io import StringIO
import re
from pathlib import Path

# 配置路径
PROJECT_ROOT = Path(__file__).parent.parent
CONFIG_DIR = PROJECT_ROOT / "config"
OUTPUT_FILE = CONFIG_DIR / "master_entities.json"

def clean_company_name(name: str) -> str:
    """
    清洗公司名称，生成基础别名。
    例如: 'Apple Inc.' -> 'Apple', 'Amazon.com, Inc.' -> 'Amazon'
    """
    # 移除常见的后缀
    suffixes = [
        r'\.?com$', r'\,?\s?Inc\.?$', r'\,?\s?Corp\.?$', r'\,?\s?Corporation$',
        r'\,?\s?Ltd\.?$', r'\,?\s?Limited$', r'\,?\s?p\.l\.c\.?$', r'\,?\s?PLC$',
        r'\,?\s?Co\.?$', r'\(The\)$', r'\,?\s?S\.A\.?$', r'\,?\s?N\.V\.?$'
    ]
    
    cleaned = name
    for suffix in suffixes:
        cleaned = re.sub(suffix, '', cleaned, flags=re.IGNORECASE).strip()
    
    # 进一步清理逗号等残余
    cleaned = cleaned.rstrip(',').strip()
    return cleaned

def fetch_live_data():
    """
    抓取 Wikipedia 上的指数成分股数据。
    """
    import requests
    headers = {
        'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    print("🌐 正在抓取 S&P 500 成分股...")
    sp500_url = "https://en.wikipedia.org/wiki/List_of_S%26P_500_companies"
    sp500_response = requests.get(sp500_url, headers=headers)
    sp500_table = pd.read_html(StringIO(sp500_response.text))[0]
    sp500_df = sp500_table[['Symbol', 'Security', 'GICS Sector']].rename(
        columns={'Symbol': 'ticker', 'Security': 'name', 'GICS Sector': 'sector'}
    )

    print("🌐 正在抓取 Nasdaq-100 成分股...")
    nasdaq_url = "https://en.wikipedia.org/wiki/Nasdaq-100"
    nasdaq_response = requests.get(nasdaq_url, headers=headers)
    nasdaq_table = pd.read_html(StringIO(nasdaq_response.text))[4] # 维度可能变化
    
    # 不同 Wikipedia 版本列名可能不同，做个兼容
    if 'Symbol' in nasdaq_table.columns:
        nasdaq_df = nasdaq_table[['Symbol', 'Company']].rename(
            columns={'Symbol': 'ticker', 'Company': 'name'}
        )
    elif 'Ticker' in nasdaq_table.columns:
        nasdaq_df = nasdaq_table[['Ticker', 'Company']].rename(
            columns={'Ticker': 'ticker', 'Company': 'name'}
        )
    elif 'Company symbol' in nasdaq_table.columns:
        nasdaq_df = nasdaq_table[['Company symbol', 'Company']].rename(
            columns={'Company symbol': 'ticker', 'Company': 'name'}
        )
    else:
        # 如果列名匹配失败，尝试位置: 第一列通常是 Company，第二列通常是 Ticker 或相反
        # Wikipedia Nasdaq-100 表格通常是: Company, Ticker...
        nasdaq_df = nasdaq_table.iloc[:, [1, 0]]
        nasdaq_df.columns = ['ticker', 'name']

    nasdaq_df['sector'] = 'Information Technology' # Nasdaq-100 默认
    
    return sp500_df, nasdaq_df

def merge_and_patch(sp500_df, nasdaq_df):
    """
    合并数据、去重、生成别名并注入补丁。
    """
    print("🔄 正在合并数据并生成别名...")
    combined_df = pd.concat([sp500_df, nasdaq_df]).drop_duplicates(subset=['ticker'])
    
    entities = {
        "companies": [],
        "macro_indicators": [],
        "metrics": []
    }

    for _, row in combined_df.iterrows():
        ticker = str(row['ticker']).lower()
        full_name = str(row['name'])
        short_name = clean_company_name(full_name).lower()
        sector = str(row['sector']).lower()
        
        aliases = list(set([ticker, short_name, full_name.lower()]))
        
        # 补丁逻辑：WDC 映射
        if ticker == 'wdc':
            aliases.extend(['sndk', 'sandisk'])
        
        entities["companies"].append({
            "ticker": ticker,
            "name": short_name,
            "full_name": full_name.lower(),
            "sector": sector,
            "aliases": aliases
        })

    # 静态字典：宏观指标 (Macro Indicators)
    entities["macro_indicators"] = [
        {"name": "fed", "aliases": ["fed", "federal reserve", "美联储", "fomc"]},
        {"name": "gdp", "aliases": ["gdp", "国内生产总值", "economic growth"]},
        {"name": "cpi", "aliases": ["cpi", "inflation", "消费者物价指数", "通胀"]},
        {"name": "interest rate", "aliases": ["interest rate", "rates", "利率", "加息", "降息"]}
    ]

    # 静态字典：投研指标 (Metrics)
    entities["metrics"] = [
        {"name": "price objective", "aliases": ["price objective", "target price", "目标价", "pt"]},
        {"name": "eps", "aliases": ["eps", "earnings per share", "每股收益"]},
        {"name": "revenue", "aliases": ["revenue", "sales", "营收", "收入"]},
        {"name": "margin", "aliases": ["margin", "gross margin", "毛利率", "profitability"]}
    ]

    # 静态字典：文档类型 (Document Types)
    entities["document_types"] = [
        "Earnings Report", "Equity Research", "Company Update", 
        "Industry Report", "Macro Research", "Guidance", "SEC Filing"
    ]

    return entities

def main():
    # 确保配置目录存在
    CONFIG_DIR.mkdir(exist_ok=True)

    try:
        sp500_df, nasdaq_df = fetch_live_data()
        master_entities = merge_and_patch(sp500_df, nasdaq_df)
        
        print(f"💾 正在保存至 {OUTPUT_FILE}...")
        with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
            json.dump(master_entities, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 成功! 共处理 {len(master_entities['companies'])} 家上市公司。")
        print("\n🚀 运行方式:")
        print(f"python {Path(__file__).relative_to(PROJECT_ROOT)}")

    except Exception as e:
        print(f"❌ 出错: {e}")

if __name__ == "__main__":
    main()
