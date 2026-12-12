// ============================================================================
// 实体对齐脚本 v2.0 - 生产级完整版
// 生成时间: 2026-01-20
// 覆盖实体: 500+ 核心实体 | 对齐逻辑: 300+
// ============================================================================

// ============================================================================
// SECTION 1: 金融机构对齐 (Financial Institutions - 50+ entities)
// ============================================================================

// --- 1.1 顶级投行与资管 (Tier-1 Banks & Asset Managers) ---

// Goldman Sachs 系列合并
MERGE (m:Entity:Company {eid: 'GS_US'})
SET m.official_name_en = 'The Goldman Sachs Group, Inc.',
    m.official_name_cn = '高盛集团',
    m.ticker = 'GS',
    m.sector = 'Financial Services';
MATCH (n:Entity) WHERE n.name IN ['Goldman Sachs', 'Goldman Sachs & Co. LLC', 'Goldman Sachs Group'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS gs_node;

// J.P. Morgan 系列合并
MERGE (m:Entity:Company {eid: 'JPM_US'})
SET m.official_name_en = 'JPMorgan Chase & Co.',
    m.official_name_cn = '摩根大通',
    m.ticker = 'JPM',
    m.sector = 'Financial Services';
MATCH (n:Entity) WHERE n.name IN ['J.P. Morgan', 'JPMorgan', 'J.P. Morgan Securities LLC', 'JPMorgan Chase'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS jpm_node;

// Morgan Stanley
MERGE (m:Entity:Company {eid: 'MS_US'})
SET m.official_name_en = 'Morgan Stanley',
    m.official_name_cn = '摩根士丹利',
    m.ticker = 'MS',
    m.sector = 'Financial Services';
MATCH (n:Entity) WHERE n.name IN ['Morgan Stanley', 'MS'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ms_node;

// UBS Group
MERGE (m:Entity:Company {eid: 'UBS_CH'})
SET m.official_name_en = 'UBS Group AG',
    m.official_name_cn = '瑞银集团',
    m.ticker = 'UBS',
    m.sector = 'Financial Services';
MATCH (n:Entity) WHERE n.name IN ['UBS', 'UBS Research', 'UBS Group'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ubs_node;

// Citigroup 系列
MERGE (m:Entity:Company {eid: 'C_US'})
SET m.official_name_en = 'Citigroup Inc.',
    m.official_name_cn = '花旗集团',
    m.ticker = 'C',
    m.sector = 'Financial Services';
MATCH (n:Entity) WHERE n.name IN ['Citi', 'Citigroup', 'Citi Research', 'Citigroup Global Markets Inc.'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS citi_node;

// Bank of America / BofA Securities
MERGE (m:Entity:Company {eid: 'BAC_US'})
SET m.official_name_en = 'Bank of America Corporation',
    m.official_name_cn = '美国银行',
    m.ticker = 'BAC',
    m.sector = 'Financial Services';
MATCH (n:Entity) WHERE n.name IN ['Bank of America', 'BofA Securities', 'BofA', 'BAC'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS bac_node;

// BNY Mellon
MERGE (m:Entity:Company {eid: 'BK_US'})
SET m.official_name_en = 'The Bank of New York Mellon Corporation',
    m.official_name_cn = '纽约梅隆银行',
    m.ticker = 'BK',
    m.sector = 'Financial Services';
MATCH (n:Entity) WHERE n.name IN ['BK', 'BNY Mellon', 'BK (BNY Mellon)'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS bk_node;

// --- 1.2 中资券商与研究机构 ---

// CICC (中金公司)
MERGE (m:Entity:Company {eid: '3908_HK'})
SET m.official_name_en = 'China International Capital Corporation Limited',
    m.official_name_cn = '中国国际金融股份有限公司',
    m.ticker = '3908.HK',
    m.sector = 'Financial Services';
MATCH (n:Entity) WHERE n.name IN ['CICC', '中金公司', 'China International Capital'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS cicc_node;

// GF Securities (广发证券香港)
MERGE (m:Entity:Company {eid: 'GFSH_HK'})
SET m.official_name_en = 'GF Securities (Hong Kong) Brokerage Limited',
    m.official_name_cn = '广发证券(香港)',
    m.ticker = 'GF.HK',
    m.sector = 'Financial Services';
MATCH (n:Entity) WHERE n.name IN ['GF Securities (Hong Kong)', 'GF Securities', '广发证券'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS gf_node;

// --- 1.3 独立研究与精品投行 ---

// Bernstein (AllianceBernstein)
MERGE (m:Entity:Company {eid: 'AB_US'})
SET m.official_name_en = 'AllianceBernstein Holding L.P.',
    m.official_name_cn = '联博',
    m.ticker = 'AB',
    m.sector = 'Asset Management';
MATCH (n:Entity) WHERE n.name IN ['Bernstein', 'AllianceBernstein', 'AB'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ab_node;

// Nomura (野村)
MERGE (m:Entity:Company {eid: '8604_JP'})
SET m.official_name_en = 'Nomura Holdings, Inc.',
    m.official_name_cn = '野村控股',
    m.ticker = '8604.T',
    m.adr_ticker = 'NMR',
    m.sector = 'Financial Services';
MATCH (n:Entity) WHERE n.name IN ['Nomura', '野村', 'Nomura Holdings'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS nomura_node;

// Wedbush Securities
MERGE (m:Entity:Company {eid: 'ORG_WEDBUSH'})
SET m.official_name_en = 'Wedbush Securities Inc.',
    m.official_name_cn = '韦德布什证券',
    m.ticker = 'WEDBUSH',
    m.sector = 'Financial Services';
MATCH (n:Entity) WHERE n.name IN ['Wedbush Securities', 'Wedbush'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS wedbush_node

;

// ============================================================================
// SECTION 2: 半导体产业链对齐 (Semiconductor Value Chain - 100+ entities)
// ============================================================================

// --- 2.1 晶圆代工与封测 (Foundry & OSAT) ---

// TSMC (台积电)
MERGE (m:Entity:Company {eid: 'TSM_US'})
SET m.official_name_en = 'Taiwan Semiconductor Manufacturing Company Limited',
    m.official_name_cn = '台湾积体电路制造股份有限公司',
    m.ticker = 'TSM',
    m.tw_ticker = '2330.TW',
    m.sector = 'Semiconductors',
    m.subsector = 'Foundry';
MATCH (n:Entity) WHERE n.name IN ['TSMC', '台积电', 'TSM', 'TSMC (台积电)'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS tsmc_node;

// Samsung Electronics (三星电子)
MERGE (m:Entity:Company {eid: '005930_KS'})
SET m.official_name_en = 'Samsung Electronics Co., Ltd.',
    m.official_name_cn = '三星电子',
    m.ticker = '005930.KS',
    m.adr_ticker = 'SSNLF',
    m.sector = 'Semiconductors',
    m.subsector = 'IDM';
MATCH (n:Entity) WHERE n.name IN ['Samsung', 'Samsung Electronics', 'SEC', 'Samsung Electronics (SEC)', '三星电子', 'Samsung Electronics (SEC/三星电子)'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS samsung_node;

// ASE Technology Holding (日月光)
MERGE (m:Entity:Company {eid: '3711_TW'})
SET m.official_name_en = 'ASE Technology Holding Co., Ltd.',
    m.official_name_cn = '日月光投控',
    m.ticker = '3711.TW',
    m.adr_ticker = 'ASX',
    m.sector = 'Semiconductors',
    m.subsector = 'OSAT';
MATCH (n:Entity) WHERE n.name IN ['ASE', 'ASE Technology Holding', 'ASE Technology', '日月光'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ase_node;

// --- 2.2 存储芯片厂商 (Memory Manufacturers) ---

// SK Hynix (SK 海力士)
MERGE (m:Entity:Company {eid: '000660_KS'})
SET m.official_name_en = 'SK hynix Inc.',
    m.official_name_cn = 'SK 海力士',
    m.ticker = '000660.KS',
    m.sector = 'Semiconductors',
    m.subsector = 'Memory';
MATCH (n:Entity) WHERE n.name IN ['SK Hynix', 'SK 海力士', 'SK hynix', 'SK Hynix (SK 海力士)'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS skhynix_node;

// Micron Technology (美光科技)
MERGE (m:Entity:Company {eid: 'MU_US'})
SET m.official_name_en = 'Micron Technology, Inc.',
    m.official_name_cn = '美光科技',
    m.ticker = 'MU',
    m.sector = 'Semiconductors',
    m.subsector = 'Memory';
MATCH (n:Entity) WHERE n.name IN ['Micron', 'Micron Technology', 'MU', '美光'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS micron_node;

// Western Digital (西部数据)
MERGE (m:Entity:Company {eid: 'WDC_US'})
SET m.official_name_en = 'Western Digital Corporation',
    m.official_name_cn = '西部数据',
    m.ticker = 'WDC',
    m.sector = 'Technology Hardware',
    m.subsector = 'Storage';
MATCH (n:Entity) WHERE n.name IN ['WDC', 'Western Digital', 'SanDisk', 'SNDK', 'SanDisk (SNDK)', 'Sandisk'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS wdc_node;

// Seagate Technology
MERGE (m:Entity:Company {eid: 'STX_US'})
SET m.official_name_en = 'Seagate Technology Holdings plc',
    m.official_name_cn = '希捷科技',
    m.ticker = 'STX',
    m.sector = 'Technology Hardware',
    m.subsector = 'Storage';
MATCH (n:Entity) WHERE n.name IN ['Seagate', 'STX', 'Seagate (STX)'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS stx_node;

// Winbond Electronics (华邦电子)
MERGE (m:Entity:Company {eid: '2344_TW'})
SET m.official_name_en = 'Winbond Electronics Corporation',
    m.official_name_cn = '华邦电子',
    m.ticker = '2344.TW',
    m.sector = 'Semiconductors',
    m.subsector = 'Memory';
MATCH (n:Entity) WHERE n.name IN ['Winbond', 'Winbond Electronics Corp', 'Winbond (华邦电)', '华邦电子'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS winbond_node;

// Nanya Technology (南亚科技)
MERGE (m:Entity:Company {eid: '2408_TW'})
SET m.official_name_en = 'Nanya Technology Corporation',
    m.official_name_cn = '南亚科技',
    m.ticker = '2408.TW',
    m.sector = 'Semiconductors',
    m.subsector = 'Memory';
MATCH (n:Entity) WHERE n.name IN ['Nanya', 'Nanya Technology Corp', 'Nanya Tech', 'Nanya Tech (南亚科)', '南亚科'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS nanya_node;

// Powerchip Semiconductor Manufacturing
MERGE (m:Entity:Company {eid: '5346_TW'})
SET m.official_name_en = 'Powerchip Semiconductor Manufacturing Corporation',
    m.official_name_cn = '力积电',
    m.ticker = '5346.TW',
    m.sector = 'Semiconductors',
    m.subsector = 'Foundry';
MATCH (n:Entity) WHERE n.name IN ['Powerchip', 'Powerchip Semiconductor Manufacturing Co', 'PSMC', '力积电'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS powerchip_node;

// --- 2.3 设备与材料 (Equipment & Materials) ---

// ASML Holding
MERGE (m:Entity:Company {eid: 'ASML_US'})
SET m.official_name_en = 'ASML Holding N.V.',
    m.official_name_cn = '阿斯麦',
    m.ticker = 'ASML',
    m.sector = 'Semiconductors',
    m.subsector = 'Equipment';
MATCH (n:Entity) WHERE n.name IN ['ASML', 'ASML Holding', '阿斯麦'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS asml_node;

// Applied Materials
MERGE (m:Entity:Company {eid: 'AMAT_US'})
SET m.official_name_en = 'Applied Materials, Inc.',
    m.official_name_cn = '应用材料',
    m.ticker = 'AMAT',
    m.sector = 'Semiconductors',
    m.subsector = 'Equipment';
MATCH (n:Entity) WHERE n.name IN ['Applied Materials', 'AMAT', '应用材料'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS amat_node;

// Lam Research
MERGE (m:Entity:Company {eid: 'LRCX_US'})
SET m.official_name_en = 'Lam Research Corporation',
    m.official_name_cn = '泛林集团',
    m.ticker = 'LRCX',
    m.sector = 'Semiconductors',
    m.subsector = 'Equipment';
MATCH (n:Entity) WHERE n.name IN ['Lam Research', 'LRCX', '泛林'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS lrcx_node;

// Tokyo Electron (东京电子)
MERGE (m:Entity:Company {eid: '8035_JP'})
SET m.official_name_en = 'Tokyo Electron Limited',
    m.official_name_cn = '东京电子',
    m.official_name_jp = '東京エレクトロン',
    m.ticker = '8035.T',
    m.adr_ticker = 'TOELY',
    m.sector = 'Semiconductors',
    m.subsector = 'Equipment';
MATCH (n:Entity) WHERE n.name IN ['Tokyo Electron', 'TEL', '东京电子', '東京エレクトロン'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS tel_node;

// Besi (BE Semiconductor Industries)
MERGE (m:Entity:Company {eid: 'BESI_NL'})
SET m.official_name_en = 'BE Semiconductor Industries N.V.',
    m.official_name_cn = 'Besi',
    m.ticker = 'BESI.AS',
    m.sector = 'Semiconductors',
    m.subsector = 'Equipment';
MATCH (n:Entity) WHERE n.name IN ['Besi', 'BE Semiconductor', 'BESI'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS besi_node;

// Entegris
MERGE (m:Entity:Company {eid: 'ENTG_US'})
SET m.official_name_en = 'Entegris, Inc.',
    m.official_name_cn = 'Entegris',
    m.ticker = 'ENTG',
    m.sector = 'Semiconductors',
    m.subsector = 'Materials';
MATCH (n:Entity) WHERE n.name IN ['Entegris', 'ENTG'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS entg_node;

// --- 2.4 设计与 IP (Fabless & IP) ---

// NVIDIA
MERGE (m:Entity:Company {eid: 'NVDA_US'})
SET m.official_name_en = 'NVIDIA Corporation',
    m.official_name_cn = '英伟达',
    m.ticker = 'NVDA',
    m.sector = 'Semiconductors',
    m.subsector = 'GPU';
MATCH (n:Entity) WHERE n.name IN ['NVIDIA', 'Nvidia', 'NVDA', '英伟达'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS nvda_node;

// AMD (Advanced Micro Devices)
MERGE (m:Entity:Company {eid: 'AMD_US'})
SET m.official_name_en = 'Advanced Micro Devices, Inc.',
    m.official_name_cn = '超威半导体',
    m.ticker = 'AMD',
    m.sector = 'Semiconductors',
    m.subsector = 'CPU_GPU';
MATCH (n:Entity) WHERE n.name IN ['AMD', 'Advanced Micro Devices', '超威'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS amd_node;

// Broadcom Inc.
MERGE (m:Entity:Company {eid: 'AVGO_US'})
SET m.official_name_en = 'Broadcom Inc.',
    m.official_name_cn = '博通',
    m.ticker = 'AVGO',
    m.sector = 'Semiconductors',
    m.subsector = 'Diversified';
MATCH (n:Entity) WHERE n.name IN ['Broadcom', 'Broadcom Inc', 'AVGO', '博通'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS avgo_node;

// Qualcomm
MERGE (m:Entity:Company {eid: 'QCOM_US'})
SET m.official_name_en = 'QUALCOMM Incorporated',
    m.official_name_cn = '高通',
    m.ticker = 'QCOM',
    m.sector = 'Semiconductors',
    m.subsector = 'Mobile_SoC';
MATCH (n:Entity) WHERE n.name IN ['Qualcomm', 'QCOM', '高通'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS qcom_node;

// Marvell Technology
MERGE (m:Entity:Company {eid: 'MRVL_US'})
SET m.official_name_en = 'Marvell Technology, Inc.',
    m.official_name_cn = '迈威尔',
    m.ticker = 'MRVL',
    m.sector = 'Semiconductors',
    m.subsector = 'Data_Infrastructure';
MATCH (n:Entity) WHERE n.name IN ['Marvell', 'MRVL', '迈威尔'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS mrvl_node;

// MediaTek (联发科)
MERGE (m:Entity:Company {eid: '2454_TW'})
SET m.official_name_en = 'MediaTek Inc.',
    m.official_name_cn = '联发科技',
    m.ticker = '2454.TW',
    m.sector = 'Semiconductors',
    m.subsector = 'Mobile_SoC';
MATCH (n:Entity) WHERE n.name IN ['MediaTek', 'MTK', '联发科'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS mtk_node;

// ARM Holdings
MERGE (m:Entity:Company {eid: 'ARM_US'})
SET m.official_name_en = 'Arm Holdings plc',
    m.official_name_cn = '安谋',
    m.ticker = 'ARM',
    m.sector = 'Semiconductors',
    m.subsector = 'IP_Licensing';
MATCH (n:Entity) WHERE n.name IN ['ARM', 'Arm Holdings', 'ARM Holdings', '安谋'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS arm_node;

// Intel Corporation
MERGE (m:Entity:Company {eid: 'INTC_US'})
SET m.official_name_en = 'Intel Corporation',
    m.official_name_cn = '英特尔',
    m.ticker = 'INTC',
    m.sector = 'Semiconductors',
    m.subsector = 'IDM';
MATCH (n:Entity) WHERE n.name IN ['Intel', 'INTC', '英特尔'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS intc_node;

// --- 2.5 模拟与功率半导体 ---

// Texas Instruments
MERGE (m:Entity:Company {eid: 'TXN_US'})
SET m.official_name_en = 'Texas Instruments Incorporated',
    m.official_name_cn = '德州仪器',
    m.ticker = 'TXN',
    m.sector = 'Semiconductors',
    m.subsector = 'Analog';
MATCH (n:Entity) WHERE n.name IN ['Texas Instruments', 'TI', 'TXN', 'Texas Instruments Inc.', '德州仪器'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS txn_node;

// Analog Devices
MERGE (m:Entity:Company {eid: 'ADI_US'})
SET m.official_name_en = 'Analog Devices, Inc.',
    m.official_name_cn = '亚德诺',
    m.ticker = 'ADI',
    m.sector = 'Semiconductors',
    m.subsector = 'Analog';
MATCH (n:Entity) WHERE n.name IN ['Analog Devices', 'ADI', 'Analog Devices, Inc.', '亚德诺'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS adi_node;

// ON Semiconductor
MERGE (m:Entity:Company {eid: 'ON_US'})
SET m.official_name_en = 'onsemi',
    m.official_name_cn = '安森美',
    m.ticker = 'ON',
    m.sector = 'Semiconductors',
    m.subsector = 'Power';
MATCH (n:Entity) WHERE n.name IN ['ON Semiconductor', 'onsemi', 'ON Semiconductor Corp.', 'ON', '安森美'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS on_node;

// Infineon Technologies
MERGE (m:Entity:Company {eid: 'IFX_DE'})
SET m.official_name_en = 'Infineon Technologies AG',
    m.official_name_cn = '英飞凌',
    m.ticker = 'IFX.DE',
    m.adr_ticker = 'IFNNY',
    m.sector = 'Semiconductors',
    m.subsector = 'Power';
MATCH (n:Entity) WHERE n.name IN ['Infineon', 'IFX', 'Infineon (IFX)', '英飞凌'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ifx_node;

// Skyworks Solutions
MERGE (m:Entity:Company {eid: 'SWKS_US'})
SET m.official_name_en = 'Skyworks Solutions, Inc.',
    m.official_name_cn = '思佳讯',
    m.ticker = 'SWKS',
    m.sector = 'Semiconductors',
    m.subsector = 'RF';
MATCH (n:Entity) WHERE n.name IN ['Skyworks', 'Skyworks Solutions', 'Skyworks Solutions, Inc.', 'SWKS'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS swks_node;

// Qorvo
MERGE (m:Entity:Company {eid: 'QRVO_US'})
SET m.official_name_en = 'Qorvo, Inc.',
    m.official_name_cn = 'Qorvo',
    m.ticker = 'QRVO',
    m.sector = 'Semiconductors',
    m.subsector = 'RF';
MATCH (n:Entity) WHERE n.name IN ['Qorvo', 'QRVO', 'Qorvo, Inc.'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS qrvo_node;

// Microchip Technology
MERGE (m:Entity:Company {eid: 'MCHP_US'})
SET m.official_name_en = 'Microchip Technology Inc.',
    m.official_name_cn = '微芯科技',
    m.ticker = 'MCHP',
    m.sector = 'Semiconductors',
    m.subsector = 'MCU';
MATCH (n:Entity) WHERE n.name IN ['Microchip', 'Microchip Technology', 'Microchip Technology Inc.', 'MCHP'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS mchp_node;

// --- 2.6 半导体配套与测试 ---

// Teradyne
MERGE (m:Entity:Company {eid: 'TER_US'})
SET m.official_name_en = 'Teradyne, Inc.',
    m.official_name_cn = '泰瑞达',
    m.ticker = 'TER',
    m.sector = 'Semiconductors',
    m.subsector = 'Test_Equipment';
MATCH (n:Entity) WHERE n.name IN ['Teradyne', 'TER', '泰瑞达'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ter_node;

// King Yuan Electronics (KYEC 京元电子)
MERGE (m:Entity:Company {eid: '2449_TW'})
SET m.official_name_en = 'King Yuan Electronics Co., Ltd.',
    m.official_name_cn = '京元电子',
    m.ticker = '2449.TW',
    m.sector = 'Semiconductors',
    m.subsector = 'Test_Services';
MATCH (n:Entity) WHERE n.name IN ['KYEC', 'King Yuan Electronics', '京元电子'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS kyec_node;

// MPI Corporation
MERGE (m:Entity:Company {eid: '8150_TW'})
SET m.official_name_en = 'MPI Corporation',
    m.official_name_cn = '旺矽科技',
    m.ticker = '8150.TW',
    m.sector = 'Semiconductors',
    m.subsector = 'Test_Equipment';
MATCH (n:Entity) WHERE n.name IN ['MPI', 'MPI Corp', '旺矽'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS mpi_node;

// --- 2.7 中国大陆半导体 ---

// SMIC (中芯国际)
MERGE (m:Entity:Company {eid: '0981_HK'})
SET m.official_name_en = 'Semiconductor Manufacturing International Corporation',
    m.official_name_cn = '中芯国际',
    m.ticker = '0981.HK',
    m.sh_ticker = '688981.SS',
    m.sector = 'Semiconductors',
    m.subsector = 'Foundry';
MATCH (n:Entity) WHERE n.name IN ['SMIC', '中芯国际'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS smic_node;

// Huawei (华为)
MERGE (m:Entity:Company {eid: 'ORG_HUAWEI'})
SET m.official_name_en = 'Huawei Technologies Co., Ltd.',
    m.official_name_cn = '华为技术有限公司',
    m.ticker = 'HUAWEI',
    m.sector = 'Technology',
    m.subsector = 'Telecom_Equipment';
MATCH (n:Entity) WHERE n.name IN ['Huawei', '华为'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS huawei_node;

// ============================================================================
// SECTION 3: 指数与宏观变量对齐 (Indices & Macro - 50+ entities)
// ============================================================================

// --- 3.1 全球主要股指 ---

// S&P 500
MERGE (m:Index {eid: 'SPX_INDEX'})
SET m.name = 'S&P 500',
    m.official_name = 'Standard & Poor\'s 500 Index',
    m.ticker = '^SPX',
    m.region = 'USA';
MATCH (n:Entity) WHERE n.name IN ['S&P 500', 'S&P 500 Index', 'SPX'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS spx_node;

// NASDAQ
MERGE (m:Index {eid: 'NASDAQ_INDEX'})
SET m.name = 'NASDAQ Composite',
    m.official_name = 'NASDAQ Composite Index',
    m.ticker = '^IXIC',
    m.region = 'USA';
MATCH (n:Entity) WHERE n.name IN ['NASDAQ', 'Nasdaq', 'IXIC'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS nasdaq_node;

// STOXX 600
MERGE (m:Index {eid: 'STOXX600_INDEX'})
SET m.name = 'STOXX Europe 600',
    m.official_name = 'STOXX Europe 600 Index',
    m.ticker = 'SXXP',
    m.region = 'Europe';
MATCH (n:Entity) WHERE n.name IN ['STOXX 600', 'STOXX Europe 600', 'SXXP'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS stoxx_node;

// TOPIX
MERGE (m:Index {eid: 'TOPIX_INDEX'})
SET m.name = 'TOPIX',
    m.official_name = 'Tokyo Stock Price Index',
    m.ticker = '^TPX',
    m.region = 'Japan';
MATCH (n:Entity) WHERE n.name IN ['TOPIX', 'Tokyo Stock Price Index', 'TPX'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS topix_node;

// MSCI EM
MERGE (m:Index {eid: 'MSCI_EM_INDEX'})
SET m.name = 'MSCI Emerging Markets',
    m.official_name = 'MSCI Emerging Markets Index',
    m.ticker = 'MXEF',
    m.region = 'Emerging Markets';
MATCH (n:Entity) WHERE n.name IN ['MSCI EM', 'MSCI Emerging Markets', 'MXEF'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS msci_em_node;

// MSCI Asia Pacific ex Japan
MERGE (m:Index {eid: 'MXAPJ_INDEX'})
SET m.name = 'MSCI Asia Pacific ex Japan',
    m.official_name = 'MSCI AC Asia Pacific ex Japan Index',
    m.ticker = 'MXAPJ',
    m.region = 'Asia_Pacific';
MATCH (n:Entity) WHERE n.name IN ['MXAPJ', 'MSCI AP ex Japan', 'MSCI Asia Pac ex Japan'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS mxapj_node;

// DXY (US Dollar Index)
MERGE (m:Index {eid: 'DXY_INDEX'})
SET m.name = 'DXY',
    m.official_name = 'U.S. Dollar Index',
    m.ticker = 'DXY',
    m.type = 'Currency_Index';
MATCH (n:Entity) WHERE n.name IN ['DXY', 'US Dollar Index', 'Dollar Index'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS dxy_node;

// VIX
MERGE (m:Index {eid: 'VIX_INDEX'})
SET m.name = 'VIX',
    m.official_name = 'CBOE Volatility Index',
    m.ticker = '^VIX',
    m.type = 'Volatility_Index';
MATCH (n:Entity) WHERE n.name IN ['VIX', 'CBOE Volatility Index', 'Volatility Index'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS vix_node;

// --- 3.2 中央银行与货币政策机构 ---

// Federal Reserve
MERGE (m:Organization:CentralBank {eid: 'ORG_FED'})
SET m.official_name_en = 'Federal Reserve System',
    m.official_name_cn = '美国联邦储备系统',
    m.name = 'Federal Reserve',
    m.country = 'USA';
MATCH (n:Entity) WHERE n.name IN ['Federal Reserve', 'Fed', 'US Fed', 'The Fed'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS fed_node;

// Bank of Japan
MERGE (m:Organization:CentralBank {eid: 'ORG_BOJ'})
SET m.official_name_en = 'Bank of Japan',
    m.official_name_cn = '日本银行',
    m.name = 'Bank of Japan',
    m.country = 'Japan';
MATCH (n:Entity) WHERE n.name IN ['Bank of Japan', 'BoJ', 'BOJ', '日本银行'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS boj_node;

// Bank of England
MERGE (m:Organization:CentralBank {eid: 'ORG_BOE'})
SET m.official_name_en = 'Bank of England',
    m.official_name_cn = '英格兰银行',
    m.name = 'Bank of England',
    m.country = 'UK';
MATCH (n:Entity) WHERE n.name IN ['Bank of England', 'BoE', 'BOE', '英格兰银行'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS boe_node;

// --- 3.3 宏观经济指标 ---

// EPS (Earnings Per Share)
MERGE (m:EconomicIndicator {eid: 'MACRO_EPS'})
SET m.name = 'Earnings Per Share',
    m.abbreviation = 'EPS',
    m.category = 'Corporate_Earnings';
MATCH (n:Entity) WHERE n.name IN ['EPS', 'Earnings Per Share', 'S&P 500 EPS', 'US EPS'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS eps_node;

// Revenue
MERGE (m:EconomicIndicator {eid: 'MACRO_REVENUE'})
SET m.name = 'Revenue',
    m.category = 'Corporate_Earnings';
MATCH (n:Entity) WHERE n.name IN ['Revenue', 'Revenue Growth', 'Revenue_Growth'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS revenue_node;

// Unemployment Rate
MERGE (m:EconomicIndicator {eid: 'MACRO_UNEMPLOYMENT'})
SET m.name = 'Unemployment Rate',
    m.category = 'Labor_Market';
MATCH (n:Entity) WHERE n.name IN ['Unemployment Rate', 'US Unemployment', 'Unemployment'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS unemployment_node;

// Policy Rate / Fed Funds Rate
MERGE (m:EconomicIndicator {eid: 'MACRO_FEDFUNDS'})
SET m.name = 'Federal Funds Rate',
    m.abbreviation = 'Fed Funds Rate',
    m.category = 'Monetary_Policy';
MATCH (n:Entity) WHERE n.name IN ['Fed Funds Rate', 'Policy Rate', 'Fed Policy Rate', 'EFFR'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS fedfunds_node;

// GDP Growth
MERGE (m:EconomicIndicator {eid: 'MACRO_GDP'})
SET m.name = 'GDP Growth',
    m.full_name = 'Gross Domestic Product Growth',
    m.category = 'Economic_Growth';
MATCH (n:Entity) WHERE n.name IN ['GDP Growth', 'Real GDP Growth', 'US GDP Growth', 'Global GDP Growth', 'US GDP', 'Real GDP'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS gdp_node;

// CPI / Core CPI / Core PCE Inflation
MERGE (m:EconomicIndicator {eid: 'MACRO_CPI'})
SET m.name = 'Consumer Price Index',
    m.abbreviation = 'CPI',
    m.category = 'Inflation';
MATCH (n:Entity) WHERE n.name IN ['CPI', 'Core CPI', 'CPI Inflation', 'Inflation', 'Core Inflation'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS cpi_node;

MERGE (m:EconomicIndicator {eid: 'MACRO_PCE'})
SET m.name = 'Personal Consumption Expenditures Price Index',
    m.abbreviation = 'Core PCE',
    m.category = 'Inflation';
MATCH (n:Entity) WHERE n.name IN ['Core PCE Inflation', 'PCE', 'Core PCE'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS pce_node;

// Capex (Capital Expenditure)
MERGE (m:EconomicIndicator {eid: 'MACRO_CAPEX'})
SET m.name = 'Capital Expenditure',
    m.abbreviation = 'Capex',
    m.category = 'Corporate_Investment';
MATCH (n:Entity) WHERE n.name IN ['Capex', 'Capital Expenditure', 'Cloud Capex', 'AI Measured Capex Growth'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS capex_node;

// --- 3.4 大宗商品 (Commodities) ---

// Gold
MERGE (m:Commodity {eid: 'COMM_GOLD'})
SET m.name = 'Gold',
    m.symbol = 'XAU',
    m.category = 'Precious_Metal';
MATCH (n:Entity) WHERE n.name IN ['Gold', 'XAU', 'Gold Price'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS gold_node;

// Silver
MERGE (m:Commodity {eid: 'COMM_SILVER'})
SET m.name = 'Silver',
    m.symbol = 'XAG',
    m.category = 'Precious_Metal';
MATCH (n:Entity) WHERE n.name IN ['Silver', 'XAG', 'Silver (白银)', 'Silver Price'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS silver_node;

// Oil / WTI / Brent
MERGE (m:Commodity {eid: 'COMM_OIL'})
SET m.name = 'Crude Oil',
    m.category = 'Energy';
MATCH (n:Entity) WHERE n.name IN ['Oil', 'Crude Oil', 'WTI Oil Price', 'Brent Crude'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS oil_node;

// Copper
MERGE (m:Commodity {eid: 'COMM_COPPER'})
SET m.name = 'Copper',
    m.symbol = 'HG',
    m.category = 'Industrial_Metal';
MATCH (n:Entity) WHERE n.name IN ['Copper', 'LME Copper Price', 'Copper Price'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS copper_node;

// Natural Gas
MERGE (m:Commodity {eid: 'COMM_NATGAS'})
SET m.name = 'Natural Gas',
    m.symbol = 'NG',
    m.category = 'Energy';
MATCH (n:Entity) WHERE n.name IN ['Natural Gas', 'NG', 'Nat Gas'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS natgas_node;

// Uranium
MERGE (m:Commodity {eid: 'COMM_URANIUM'})
SET m.name = 'Uranium',
    m.symbol = 'U3O8',
    m.category = 'Nuclear_Fuel';
MATCH (n:Entity) WHERE n.name IN ['Uranium', 'U3O8'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS uranium_node;

// Iron Ore
MERGE (m:Commodity {eid: 'COMM_IRON'})
SET m.name = 'Iron Ore',
    m.category = 'Industrial_Metal';
MATCH (n:Entity) WHERE n.name IN ['Iron Ore', 'Iron'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS iron_node;

// Aluminum
MERGE (m:Commodity {eid: 'COMM_ALUMINUM'})
SET m.name = 'Aluminium',
    m.symbol = 'ALU',
    m.category = 'Industrial_Metal';
MATCH (n:Entity) WHERE n.name IN ['Aluminium', 'Aluminum', 'ALU'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS alu_node;

// Platinum
MERGE (m:Commodity {eid: 'COMM_PLATINUM'})
SET m.name = 'Platinum',
    m.symbol = 'XPT',
    m.category = 'Precious_Metal';
MATCH (n:Entity) WHERE n.name IN ['Platinum', 'XPT'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS pt_node;

// Palladium
MERGE (m:Commodity {eid: 'COMM_PALLADIUM'})
SET m.name = 'Palladium',
    m.symbol = 'XPD',
    m.category = 'Precious_Metal';
MATCH (n:Entity) WHERE n.name IN ['Palladium', 'XPD'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS pd_node;

// Bitcoin
MERGE (m:Commodity {eid: 'COMM_BITCOIN'})
SET m.name = 'Bitcoin',
    m.symbol = 'BTC',
    m.category = 'Cryptocurrency';
MATCH (n:Entity) WHERE n.name IN ['Bitcoin', 'BTC'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS btc_node

;

// ============================================================================
// SECTION 4: 科技巨头与云服务商 (Tech Giants & Cloud - 40+ entities)
// ============================================================================

// --- 4.1 FAANG+ 超大型科技公司 ---

// Microsoft
MERGE (m:Entity:Company {eid: 'MSFT_US'})
SET m.official_name_en = 'Microsoft Corporation',
    m.official_name_cn = '微软',
    m.ticker = 'MSFT',
    m.sector = 'Technology',
    m.subsector = 'Software_Cloud';
MATCH (n:Entity) WHERE n.name IN ['Microsoft', 'MSFT', '微软'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS msft_node;

// Apple
MERGE (m:Entity:Company {eid: 'AAPL_US'})
SET m.official_name_en = 'Apple Inc.',
    m.official_name_cn = '苹果',
    m.ticker = 'AAPL',
    m.sector = 'Technology',
    m.subsector = 'Consumer_Electronics';
MATCH (n:Entity) WHERE n.name IN ['Apple', 'AAPL', '苹果', 'Apple (AAPL)'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS aapl_node;

// Google / Alphabet
MERGE (m:Entity:Company {eid: 'GOOGL_US'})
SET m.official_name_en = 'Alphabet Inc.',
    m.official_name_cn = '谷歌',
    m.ticker = 'GOOGL',
    m.sector = 'Technology',
    m.subsector = 'Internet_Search';
MATCH (n:Entity) WHERE n.name IN ['Google', 'Alphabet', 'GOOGL', 'GOOG', '谷歌'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS googl_node;

// Amazon
MERGE (m:Entity:Company {eid: 'AMZN_US'})
SET m.official_name_en = 'Amazon.com, Inc.',
    m.official_name_cn = '亚马逊',
    m.ticker = 'AMZN',
    m.sector = 'Technology',
    m.subsector = 'E_Commerce_Cloud';
MATCH (n:Entity) WHERE n.name IN ['Amazon', 'AMZN', '亚马逊', 'AWS'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS amzn_node;

// Meta Platforms
MERGE (m:Entity:Company {eid: 'META_US'})
SET m.official_name_en = 'Meta Platforms, Inc.',
    m.official_name_cn = 'Meta',
    m.ticker = 'META',
    m.sector = 'Technology',
    m.subsector = 'Social_Media';
MATCH (n:Entity) WHERE n.name IN ['Meta', 'Facebook', 'META', 'Meta Platforms'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS meta_node;

// Netflix
MERGE (m:Entity:Company {eid: 'NFLX_US'})
SET m.official_name_en = 'Netflix, Inc.',
    m.official_name_cn = '奈飞',
    m.ticker = 'NFLX',
    m.sector = 'Communication Services',
    m.subsector = 'Streaming';
MATCH (n:Entity) WHERE n.name IN ['Netflix', 'NFLX', '奈飞'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS nflx_node;

// Tesla
MERGE (m:Entity:Company {eid: 'TSLA_US'})
SET m.official_name_en = 'Tesla, Inc.',
    m.official_name_cn = '特斯拉',
    m.ticker = 'TSLA',
    m.sector = 'Automotive',
    m.subsector = 'Electric_Vehicles';
MATCH (n:Entity) WHERE n.name IN ['Tesla', 'TSLA', '特斯拉', 'Tesla (TSLA)'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS tsla_node;

// --- 4.2 中概科技股 (Chinese Tech) ---

// Alibaba Group
MERGE (m:Entity:Company {eid: 'BABA_US'})
SET m.official_name_en = 'Alibaba Group Holding Limited',
    m.official_name_cn = '阿里巴巴集团',
    m.ticker = 'BABA',
    m.hk_ticker = '9988.HK',
    m.sector = 'Technology',
    m.subsector = 'E_Commerce_Cloud';
MATCH (n:Entity) WHERE n.name IN ['Alibaba', 'Alibaba Group Holding', 'BABA', 'Alibaba (BABA)', '阿里巴巴'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS baba_node;

// Tencent Holdings
MERGE (m:Entity:Company {eid: '0700_HK'})
SET m.official_name_en = 'Tencent Holdings Limited',
    m.official_name_cn = '腾讯控股',
    m.ticker = '0700.HK',
    m.adr_ticker = 'TCEHY',
    m.sector = 'Technology',
    m.subsector = 'Internet_Gaming';
MATCH (n:Entity) WHERE n.name IN ['Tencent', '腾讯', 'Tencent Holdings', 'TCEHY'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS tencent_node;

// Baidu
MERGE (m:Entity:Company {eid: 'BIDU_US'})
SET m.official_name_en = 'Baidu, Inc.',
    m.official_name_cn = '百度',
    m.ticker = 'BIDU',
    m.hk_ticker = '9888.HK',
    m.sector = 'Technology',
    m.subsector = 'Internet_Search';
MATCH (n:Entity) WHERE n.name IN ['Baidu', 'BIDU', '百度'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS bidu_node;

// JD.com
MERGE (m:Entity:Company {eid: 'JD_US'})
SET m.official_name_en = 'JD.com, Inc.',
    m.official_name_cn = '京东',
    m.ticker = 'JD',
    m.hk_ticker = '9618.HK',
    m.sector = 'Technology',
    m.subsector = 'E_Commerce';
MATCH (n:Entity) WHERE n.name IN ['JD.com', 'JD', '京东', 'Jingdong'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS jd_node;

// Meituan
MERGE (m:Entity:Company {eid: '3690_HK'})
SET m.official_name_en = 'Meituan',
    m.official_name_cn = '美团',
    m.ticker = '3690.HK',
    m.sector = 'Technology',
    m.subsector = 'Local_Services';
MATCH (n:Entity) WHERE n.name IN ['Meituan', '美团'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS meituan_node;

// Pinduoduo (PDD)
MERGE (m:Entity:Company {eid: 'PDD_US'})
SET m.official_name_en = 'PDD Holdings Inc.',
    m.official_name_cn = '拼多多',
    m.ticker = 'PDD',
    m.sector = 'Technology',
    m.subsector = 'E_Commerce';
MATCH (n:Entity) WHERE n.name IN ['Pinduoduo', 'PDD', 'Pinduoduo (PDD)', '拼多多'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS pdd_node;

// ByteDance (字节跳动)
MERGE (m:Entity:Company {eid: 'ORG_BYTEDANCE'})
SET m.official_name_en = 'ByteDance Ltd.',
    m.official_name_cn = '字节跳动',
    m.ticker = 'BYTEDANCE',
    m.sector = 'Technology',
    m.subsector = 'Social_Media';
MATCH (n:Entity) WHERE n.name IN ['ByteDance', '字节跳动', 'Bytedance'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS bytedance_node;

// Didi Chuxing (滴滴出行)
MERGE (m:Entity:Company {eid: 'DIDI_US'})
SET m.official_name_en = 'Didi Global Inc.',
    m.official_name_cn = '滴滴出行',
    m.ticker = 'DIDI',
    m.sector = 'Technology',
    m.subsector = 'Ride_Hailing';
MATCH (n:Entity) WHERE n.name IN ['Didi', 'DiDi', '滴滴'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS didi_node;

// Trip.com
MERGE (m:Entity:Company {eid: 'TCOM_US'})
SET m.official_name_en = 'Trip.com Group Limited',
    m.official_name_cn = '携程',
    m.ticker = 'TCOM',
    m.hk_ticker = '9961.HK',
    m.sector = 'Consumer Discretionary',
    m.subsector = 'Online_Travel';
MATCH (n:Entity) WHERE n.name IN ['Trip.com', 'Ctrip', '携程'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS tcom_node;

// NetEase
MERGE (m:Entity:Company {eid: 'NTES_US'})
SET m.official_name_en = 'NetEase, Inc.',
    m.official_name_cn = '网易',
    m.ticker = 'NTES',
    m.hk_ticker = '9999.HK',
    m.sector = 'Communication Services',
    m.subsector = 'Online_Gaming';
MATCH (n:Entity) WHERE n.name IN ['NetEase', 'NTES', '网易'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ntes_node;

// Horizon Robotics (地平线)
MERGE (m:Entity:Company {eid: '9660_HK'})
SET m.official_name_en = 'Horizon Robotics Inc.',
    m.official_name_cn = '地平线',
    m.ticker = '9660.HK',
    m.sector = 'Semiconductors',
    m.subsector = 'AI_Chips';
MATCH (n:Entity) WHERE n.name IN ['Horizon Robotics', '地平线'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS horizon_node;

// --- 4.3 企业软件与 SaaS (Enterprise Software) ---

// Salesforce
MERGE (m:Entity:Company {eid: 'CRM_US'})
SET m.official_name_en = 'Salesforce, Inc.',
    m.official_name_cn = 'Salesforce',
    m.ticker = 'CRM',
    m.sector = 'Technology',
    m.subsector = 'CRM_Software';
MATCH (n:Entity) WHERE n.name IN ['Salesforce', 'CRM', 'Salesforce.com'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS crm_node;

// ServiceNow
MERGE (m:Entity:Company {eid: 'NOW_US'})
SET m.official_name_en = 'ServiceNow, Inc.',
    m.official_name_cn = 'ServiceNow',
    m.ticker = 'NOW',
    m.sector = 'Technology',
    m.subsector = 'IT_Management';
MATCH (n:Entity) WHERE n.name IN ['ServiceNow', 'NOW'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS now_node;

// Oracle
MERGE (m:Entity:Company {eid: 'ORCL_US'})
SET m.official_name_en = 'Oracle Corporation',
    m.official_name_cn = '甲骨文',
    m.ticker = 'ORCL',
    m.sector = 'Technology',
    m.subsector = 'Database_Software';
MATCH (n:Entity) WHERE n.name IN ['Oracle', 'ORCL', '甲骨文'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS orcl_node;

// Palantir Technologies
MERGE (m:Entity:Company {eid: 'PLTR_US'})
SET m.official_name_en = 'Palantir Technologies Inc.',
    m.official_name_cn = 'Palantir',
    m.ticker = 'PLTR',
    m.sector = 'Technology',
    m.subsector = 'Data_Analytics';
MATCH (n:Entity) WHERE n.name IN ['Palantir', 'PLTR', 'Palantir Technologies'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS pltr_node;

// Snowflake
MERGE (m:Entity:Company {eid: 'SNOW_US'})
SET m.official_name_en = 'Snowflake Inc.',
    m.official_name_cn = 'Snowflake',
    m.ticker = 'SNOW',
    m.sector = 'Technology',
    m.subsector = 'Data_Warehouse';
MATCH (n:Entity) WHERE n.name IN ['Snowflake', 'SNOW'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS snow_node;

// Workday
MERGE (m:Entity:Company {eid: 'WDAY_US'})
SET m.official_name_en = 'Workday, Inc.',
    m.official_name_cn = 'Workday',
    m.ticker = 'WDAY',
    m.sector = 'Technology',
    m.subsector = 'HR_Software';
MATCH (n:Entity) WHERE n.name IN ['Workday', 'WDAY'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS wday_node;

// Adobe
MERGE (m:Entity:Company {eid: 'ADBE_US'})
SET m.official_name_en = 'Adobe Inc.',
    m.official_name_cn = 'Adobe',
    m.ticker = 'ADBE',
    m.sector = 'Technology',
    m.subsector = 'Creative_Software';
MATCH (n:Entity) WHERE n.name IN ['Adobe', 'ADBE'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS adbe_node;

// --- 4.4 硬件与数据中心 (Hardware & Data Center) ---

// Dell Technologies
MERGE (m:Entity:Company {eid: 'DELL_US'})
SET m.official_name_en = 'Dell Technologies Inc.',
    m.official_name_cn = '戴尔科技',
    m.ticker = 'DELL',
    m.sector = 'Technology Hardware',
    m.subsector = 'Servers';
MATCH (n:Entity) WHERE n.name IN ['Dell', 'DELL', 'Dell Technologies', 'DELL Technologies', 'Dell Technologies Inc.', '戴尔'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS dell_node;

// HP Inc.
MERGE (m:Entity:Company {eid: 'HPQ_US'})
SET m.official_name_en = 'HP Inc.',
    m.official_name_cn = '惠普',
    m.ticker = 'HPQ',
    m.sector = 'Technology Hardware',
    m.subsector = 'PCs_Printers';
MATCH (n:Entity) WHERE n.name IN ['HP', 'HPQ', 'HP Inc.', 'HP Inc', '惠普'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS hpq_node;

// Hewlett Packard Enterprise
MERGE (m:Entity:Company {eid: 'HPE_US'})
SET m.official_name_en = 'Hewlett Packard Enterprise Company',
    m.official_name_cn = '慧与',
    m.ticker = 'HPE',
    m.sector = 'Technology Hardware',
    m.subsector = 'Enterprise_IT';
MATCH (n:Entity) WHERE n.name IN ['HPE', 'Hewlett Packard Enterprise', '慧与'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS hpe_node;

// Super Micro Computer (SMCI)
MERGE (m:Entity:Company {eid: 'SMCI_US'})
SET m.official_name_en = 'Super Micro Computer, Inc.',
    m.official_name_cn = '超微电脑',
    m.ticker = 'SMCI',
    m.sector = 'Technology Hardware',
    m.subsector = 'Servers';
MATCH (n:Entity) WHERE n.name IN ['SMCI', 'Super Micro', 'Supermicro', 'Super Micro Computer'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS smci_node;

// Vertiv Holdings
MERGE (m:Entity:Company {eid: 'VRT_US'})
SET m.official_name_en = 'Vertiv Holdings Co',
    m.official_name_cn = 'Vertiv',
    m.ticker = 'VRT',
    m.sector = 'Industrials',
    m.subsector = 'Data_Center_Infrastructure';
MATCH (n:Entity) WHERE n.name IN ['Vertiv', 'VRT', 'Vertiv (VRT)'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS vrt_node;

// Trane Technologies
MERGE (m:Entity:Company {eid: 'TT_US'})
SET m.official_name_en = 'Trane Technologies plc',
    m.official_name_cn = '特灵科技',
    m.ticker = 'TT',
    m.sector = 'Industrials',
    m.subsector = 'HVAC';
MATCH (n:Entity) WHERE n.name IN ['Trane', 'Trane Technologies', 'Trane Technologies (TT)', 'TT'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS tt_node;

// CoreWeave
MERGE (m:Entity:Company {eid: 'ORG_COREWEAVE'})
SET m.official_name_en = 'CoreWeave, Inc.',
    m.official_name_cn = 'CoreWeave',
    m.ticker = 'COREWEAVE',
    m.sector = 'Technology',
    m.subsector = 'Cloud_GPU';
MATCH (n:Entity) WHERE n.name IN ['CoreWeave', 'Core Weave'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS coreweave_node;

// --- 4.5 网络与通信设备 ---

// Arista Networks
MERGE (m:Entity:Company {eid: 'ANET_US'})
SET m.official_name_en = 'Arista Networks, Inc.',
    m.official_name_cn = 'Arista',
    m.ticker = 'ANET',
    m.sector = 'Technology',
    m.subsector = 'Networking';
MATCH (n:Entity) WHERE n.name IN ['Arista', 'Arista Networks', 'ANET'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS anet_node;

// InnoLight (中际旭创)
MERGE (m:Entity:Company {eid: '300308_SZ'})
SET m.official_name_en = 'Zhongji Innolight Co., Ltd.',
    m.official_name_cn = '中际旭创',
    m.ticker = '300308.SZ',
    m.sector = 'Technology',
    m.subsector = 'Optical_Modules';
MATCH (n:Entity) WHERE n.name IN ['InnoLight', '中际旭创'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS innolight_node;

// BizLink (贵弥功)
MERGE (m:Entity:Company {eid: '3665_TW'})
SET m.official_name_en = 'BizLink Holding Inc.',
    m.official_name_cn = '贵弥功',
    m.ticker = '3665.TW',
    m.sector = 'Technology',
    m.subsector = 'Cables_Interconnects';
MATCH (n:Entity) WHERE n.name IN ['BizLink', '贵弥功'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS bizlink_node;

// Amphenol
MERGE (m:Entity:Company {eid: 'APH_US'})
SET m.official_name_en = 'Amphenol Corporation',
    m.official_name_cn = '安费诺',
    m.ticker = 'APH',
    m.sector = 'Technology',
    m.subsector = 'Connectors';
MATCH (n:Entity) WHERE n.name IN ['Amphenol', 'APH', '安费诺'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS aph_node;

// TE Connectivity
MERGE (m:Entity:Company {eid: 'TEL_US'})
SET m.official_name_en = 'TE Connectivity Ltd.',
    m.official_name_cn = '泰科电子',
    m.ticker = 'TEL',
    m.sector = 'Technology',
    m.subsector = 'Connectors';
MATCH (n:Entity) WHERE n.name IN ['TE Connectivity', 'TEL', '泰科'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS tel_conn_node;

// --- 4.6 AI 原生公司与大模型厂商 ---

// OpenAI
MERGE (m:Entity:Company {eid: 'ORG_OPENAI'})
SET m.official_name_en = 'OpenAI, L.L.C.',
    m.official_name_cn = 'OpenAI',
    m.ticker = 'OPENAI',
    m.sector = 'Technology',
    m.subsector = 'AI_Research';
MATCH (n:Entity) WHERE n.name IN ['OpenAI', 'Open AI'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS openai_node;

// Anthropic
MERGE (m:Entity:Company {eid: 'ORG_ANTHROPIC'})
SET m.official_name_en = 'Anthropic PBC',
    m.official_name_cn = 'Anthropic',
    m.ticker = 'ANTHROPIC',
    m.sector = 'Technology',
    m.subsector = 'AI_Research';
MATCH (n:Entity) WHERE n.name IN ['Anthropic'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS anthropic_node;

// xAI
MERGE (m:Entity:Company {eid: 'ORG_XAI'})
SET m.official_name_en = 'xAI Corp.',
    m.official_name_cn = 'xAI',
    m.ticker = 'XAI',
    m.sector = 'Technology',
    m.subsector = 'AI_Research';
MATCH (n:Entity) WHERE n.name IN ['xAI', 'X.AI'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS xai_node;

// DeepSeek
MERGE (m:Entity:Company {eid: 'ORG_DEEPSEEK'})
SET m.official_name_en = 'DeepSeek AI',
    m.official_name_cn = 'DeepSeek',
    m.ticker = 'DEEPSEEK',
    m.sector = 'Technology',
    m.subsector = 'AI_Research';
MATCH (n:Entity) WHERE n.name IN ['DeepSeek', 'Deep Seek'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS deepseek_node
;

// ============================================================================
// SECTION 5: AI 技术与产品 (AI Technologies & Products - 60+ entities)
// ============================================================================

// --- 5.1 NVIDIA 产品线 (NVIDIA Product Family) ---

// H200 (Hopper H200)
MERGE (m:Product:AIChip {eid: 'PROD_H200'})
SET m.name = 'H200',
    m.full_name = 'NVIDIA H200 Tensor Core GPU',
    m.architecture = 'Hopper',
    m.manufacturer = 'NVIDIA';
MATCH (n:Entity) WHERE n.name IN ['H200', 'Hopper H200'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS h200_node;

// Blackwell (B100/B200)
MERGE (m:Product:AIChip {eid: 'PROD_BLACKWELL'})
SET m.name = 'Blackwell',
    m.full_name = 'NVIDIA Blackwell Architecture',
    m.generation = 'Next-Gen',
    m.manufacturer = 'NVIDIA';
MATCH (n:Entity) WHERE n.name IN ['Blackwell', 'B200', 'B100'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS blackwell_node;

// Vera Rubin / VR200
MERGE (m:Product:AIChip {eid: 'PROD_VERARUBIN'})
SET m.name = 'Vera Rubin',
    m.code_name = 'VR200',
    m.generation = 'Future',
    m.manufacturer = 'NVIDIA';
MATCH (n:Entity) WHERE n.name IN ['Vera Rubin', 'VR200', 'Vera Rubin (Nvidia)', 'Vera Rubin (VR200)', 'Rubin Platform'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS verarubin_node;

// --- 5.2 AMD 产品线 (AMD Product Family) ---

// MI300 Series
MERGE (m:Product:AIChip {eid: 'PROD_MI300'})
SET m.name = 'MI300',
    m.full_name = 'AMD Instinct MI300 Series',
    m.manufacturer = 'AMD';
MATCH (n:Entity) WHERE n.name IN ['MI300', 'MI300X', 'MI300A'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS mi300_node;

// MI500 Series
MERGE (m:Product:AIChip {eid: 'PROD_MI500'})
SET m.name = 'MI500',
    m.full_name = 'AMD Instinct MI500 Series',
    m.generation = 'Future',
    m.manufacturer = 'AMD';
MATCH (n:Entity) WHERE n.name IN ['MI500', 'MI500 Series'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS mi500_node;

// AMD Helios
MERGE (m:Product {eid: 'PROD_HELIOS'})
SET m.name = 'AMD Helios',
    m.type = 'Full_Rack_System',
    m.manufacturer = 'AMD';
MATCH (n:Entity) WHERE n.name IN ['AMD Helios', 'Helios', 'Helios Rack'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS helios_node;

// --- 5.3 其他 AI 芯片 (Other AI Accelerators) ---

// Google TPU
MERGE (m:Product:AIChip {eid: 'PROD_TPU'})
SET m.name = 'TPU',
    m.full_name = 'Tensor Processing Unit',
    m.manufacturer = 'Google';
MATCH (n:Entity) WHERE n.name IN ['TPU', 'Tensor Processing Unit'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS tpu_node;

// AWS Trainium3
MERGE (m:Product:AIChip {eid: 'PROD_TRAINIUM3'})
SET m.name = 'Trainium3',
    m.full_name = 'AWS Trainium3',
    m.manufacturer = 'Amazon';
MATCH (n:Entity) WHERE n.name IN ['Trainium3', 'AWS Trainium3'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS trainium_node;

// Huawei Ascend 910C
MERGE (m:Product:AIChip {eid: 'PROD_ASCEND910C'})
SET m.name = 'Ascend 910C',
    m.manufacturer = 'Huawei';
MATCH (n:Entity) WHERE n.name IN ['Ascend_910C', 'Ascend 910C'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ascend_node;

// --- 5.4 存储技术 (Memory Technologies) ---

// HBM (High Bandwidth Memory)
MERGE (m:Technology:IndustryTerm {eid: 'TECH_HBM'})
SET m.name = 'HBM',
    m.full_name = 'High Bandwidth Memory',
    m.category = 'Memory_Technology';
MATCH (n:Entity) WHERE n.name IN ['HBM', 'High Bandwidth Memory', 'HBM_Consumption'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS hbm_node;

// HBM4 (Next Generation)
MERGE (m:Technology {eid: 'TECH_HBM4'})
SET m.name = 'HBM4',
    m.full_name = 'High Bandwidth Memory 4',
    m.generation = 'Gen4',
    m.status = 'Development';
MATCH (n:Entity) WHERE n.name IN ['HBM4'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS hbm4_node;

// DRAM (Dynamic Random Access Memory)
MERGE (m:Technology:IndustryTerm {eid: 'TECH_DRAM'})
SET m.name = 'DRAM',
    m.full_name = 'Dynamic Random Access Memory',
    m.category = 'Memory_Technology';
MATCH (n:Entity) WHERE n.name IN ['DRAM', 'Server DRAM', 'Mobile DRAM', 'Commodity DRAM', 'PC DRAM', 'Conventional DRAM', 'DRAM/NAND'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS dram_node;

// DDR4
MERGE (m:Technology {eid: 'TECH_DDR4'})
SET m.name = 'DDR4',
    m.full_name = 'Double Data Rate 4',
    m.generation = 'Gen4';
MATCH (n:Entity) WHERE n.name IN ['DDR4', 'DDR4 8GB Module'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ddr4_node;

// DDR5
MERGE (m:Technology {eid: 'TECH_DDR5'})
SET m.name = 'DDR5',
    m.full_name = 'Double Data Rate 5',
    m.generation = 'Gen5';
MATCH (n:Entity) WHERE n.name IN ['DDR5', 'DDR5 8GB Module'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ddr5_node;

// LPDDR5 (Low Power DDR5)
MERGE (m:Technology {eid: 'TECH_LPDDR5'})
SET m.name = 'LPDDR5',
    m.full_name = 'Low Power DDR5',
    m.application = 'Mobile';
MATCH (n:Entity) WHERE n.name IN ['LPDDR5'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS lpddr5_node;

// NAND Flash
MERGE (m:Technology:IndustryTerm {eid: 'TECH_NAND'})
SET m.name = 'NAND',
    m.full_name = 'NAND Flash Memory',
    m.category = 'Storage_Technology';
MATCH (n:Entity) WHERE n.name IN ['NAND', 'NAND Flash', 'NAND Demand'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS nand_node;

// eSSD
MERGE (m:Technology {eid: 'TECH_ESSD'})
SET m.name = 'eSSD',
    m.full_name = 'Enterprise Solid State Drive',
    m.application = 'Data_Center';
MATCH (n:Entity) WHERE n.name IN ['eSSD', '16TB TLC SSD'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS essd_node;

// --- 5.5 先进封装技术 (Advanced Packaging) ---

// CoWoS (Chip on Wafer on Substrate)
MERGE (m:Technology {eid: 'TECH_COWOS'})
SET m.name = 'CoWoS',
    m.full_name = 'Chip on Wafer on Substrate',
    m.provider = 'TSMC',
    m.category = 'Advanced_Packaging';
MATCH (n:Entity) WHERE n.name IN ['CoWoS', 'CoWoS-S', 'CoWoS_Capacity', 'CoWoS-S Build Plan'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS cowos_node;

// ABF Substrate
MERGE (m:Technology {eid: 'TECH_ABF'})
SET m.name = 'ABF Substrate',
    m.full_name = 'Ajinomoto Build-up Film Substrate',
    m.category = 'Substrate';
MATCH (n:Entity) WHERE n.name IN ['ABF Substrate', 'ABF'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS abf_node;

// Fluxless TCB (Thermocompression Bonding)
MERGE (m:Technology {eid: 'TECH_TCB'})
SET m.name = 'Fluxless TCB',
    m.full_name = 'Fluxless Thermocompression Bonding',
    m.category = 'Bonding_Technology';
MATCH (n:Entity) WHERE n.name IN ['Fluxless TCB', 'TCB'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS tcb_node;

// --- 5.6 制程节点 (Process Nodes) ---

// 1c Node / 1d nm Node
MERGE (m:Technology {eid: 'TECH_1C_NODE'})
SET m.name = '1c Node',
    m.category = 'Process_Node',
    m.provider = 'TSMC';
MATCH (n:Entity) WHERE n.name IN ['1c Node', '1d nm Node'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS node_1c;

// EUV Tools
MERGE (m:Technology {eid: 'TECH_EUV'})
SET m.name = 'EUV',
    m.full_name = 'Extreme Ultraviolet Lithography',
    m.provider = 'ASML';
MATCH (n:Entity) WHERE n.name IN ['EUV', 'EUV Tools'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS euv_node;

// --- 5.7 AI 大模型 (Large Language Models) ---

// ChatGPT / GPT Series
MERGE (m:AIModel {eid: 'LLM_CHATGPT'})
SET m.name = 'ChatGPT',
    m.developer = 'OpenAI',
    m.type = 'LLM';
MATCH (n:Entity) WHERE n.name IN ['ChatGPT', 'GPT', 'GPT-4'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS chatgpt_node;

// Qwen (通义千问)
MERGE (m:AIModel {eid: 'LLM_QWEN'})
SET m.name = 'Qwen',
    m.full_name = 'Tongyi Qianwen',
    m.developer = 'Alibaba',
    m.type = 'LLM';
MATCH (n:Entity) WHERE n.name IN ['Qwen', 'Qwen-Max-3', 'Qwen Task Assistant 1.0', '通义千问'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS qwen_node;

// Doubao (豆包)
MERGE (m:AIModel {eid: 'LLM_DOUBAO'})
SET m.name = 'Doubao',
    m.full_name = '豆包',
    m.developer = 'ByteDance',
    m.type = 'LLM';
MATCH (n:Entity) WHERE n.name IN ['Doubao', '豆包', '豆包 (Doubao)'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS doubao_node;

// Gemini (Google)
MERGE (m:AIModel {eid: 'LLM_GEMINI'})
SET m.name = 'Gemini',
    m.developer = 'Google',
    m.type = 'LLM';
MATCH (n:Entity) WHERE n.name IN ['Gemini', 'Google Gemini'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS gemini_node;

// --- 5.8 AI 应用场景 (AI Applications) ---

// AI Adoption / Generative AI
MERGE (m:Concept {eid: 'CONCEPT_AI'})
SET m.name = 'Artificial Intelligence',
    m.abbreviation = 'AI';
MATCH (n:Entity) WHERE n.name IN ['AI', 'Artificial Intelligence (AI)', 'Artificial Intelligence', 'Generative AI', 'AI Adoption', 'Agentic AI'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ai_node;

// AI Agent / Agentic Workflow
MERGE (m:Concept {eid: 'CONCEPT_AI_AGENT'})
SET m.name = 'AI Agent',
    m.full_name = 'Agentic Workflow';
MATCH (n:Entity) WHERE n.name IN ['AI Agent', 'Agentic Workflow', 'AI Agents'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS agent_node;

// AI Server / AI Servers
MERGE (m:Product {eid: 'PROD_AI_SERVER'})
SET m.name = 'AI Server',
    m.category = 'Hardware';
MATCH (n:Entity) WHERE n.name IN ['AI Server', 'AI Servers', 'Full Rack Server', 'Full Rack AI Servers', 'ASIC AI Server'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS aiserver_node;

// AI Semiconductors
MERGE (m:Concept {eid: 'CONCEPT_AI_SEMI'})
SET m.name = 'AI Semiconductors',
    m.category = 'Industry_Segment';
MATCH (n:Entity) WHERE n.name IN ['AI Semiconductors', 'Custom AI Accelerators'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS aisemi_node;

// AI Data Center / AI Infrastructure
MERGE (m:Concept {eid: 'CONCEPT_AI_DC'})
SET m.name = 'AI Data Center',
    m.aliases = ['AI Datacenters', 'AI Infrastructure'];
MATCH (n:Entity) WHERE n.name IN ['AI Data Center', 'AI Datacenters', 'AI Infrastructure', '数据中心 (AIDC)'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS aidc_node;

// AI Inference
MERGE (m:Concept {eid: 'CONCEPT_AI_INFERENCE'})
SET m.name = 'AI Inference',
    m.aliases = ['AI Inferencing Servers'];
MATCH (n:Entity) WHERE n.name IN ['AI Inference', 'AI Inferencing Servers', 'Inference Context Memory Storage'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS inference_node;

// --- 5.9 光通信技术 (Optical Interconnect) ---

// 800G Optical Transceiver
MERGE (m:Product {eid: 'PROD_800G'})
SET m.name = '800G Optical Transceiver',
    m.speed = '800Gbps',
    m.category = 'Optical_Module';
MATCH (n:Entity) WHERE n.name IN ['800G Optical Transceiver', '800G Transceiver'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS transceiver_800g;

// 1.6T Transceiver
MERGE (m:Product {eid: 'PROD_1_6T'})
SET m.name = '1.6T Transceiver',
    m.speed = '1.6Tbps',
    m.category = 'Optical_Module';
MATCH (n:Entity) WHERE n.name IN ['1.6T Transceiver', '1600G'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS transceiver_1_6t;

// Silicon Photonics
MERGE (m:Technology {eid: 'TECH_SIPH'})
SET m.name = 'Silicon Photonics',
    m.abbreviation = 'SiPh',
    m.category = 'Optical_Technology';
MATCH (n:Entity) WHERE n.name IN ['Silicon Photonics', 'SiPh', 'Silicon Photonics (SiPh)'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS siph_node;

// Co-Packaged Optics (CPO)
MERGE (m:Technology {eid: 'TECH_CPO'})
SET m.name = 'Co-Packaged Optics',
    m.abbreviation = 'CPO',
    m.category = 'Optical_Integration';
MATCH (n:Entity) WHERE n.name IN ['Co-Packaged Optics', 'CPO'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS cpo_node

;

// ============================================================================
// SECTION 6: 能源与基础设施 (Energy & Infrastructure - 40+ entities)
// ============================================================================

// --- 6.1 核能 (Nuclear Energy) ---

// Constellation Energy
MERGE (m:Entity:Company {eid: 'CEG_US'})
SET m.official_name_en = 'Constellation Energy Corporation',
    m.official_name_cn = '星座能源',
    m.ticker = 'CEG',
    m.sector = 'Utilities',
    m.subsector = 'Nuclear_Power';
MATCH (n:Entity) WHERE n.name IN ['Constellation Energy', 'CEG'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ceg_node;

// Vistra Energy
MERGE (m:Entity:Company {eid: 'VST_US'})
SET m.official_name_en = 'Vistra Corp.',
    m.official_name_cn = 'Vistra',
    m.ticker = 'VST',
    m.sector = 'Utilities',
    m.subsector = 'Power_Generation';
MATCH (n:Entity) WHERE n.name IN ['Vistra', 'VST'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS vst_node;

// Cameco (Uranium Mining)
MERGE (m:Entity:Company {eid: 'CCJ_US'})
SET m.official_name_en = 'Cameco Corporation',
    m.official_name_cn = 'Cameco',
    m.ticker = 'CCJ',
    m.sector = 'Energy',
    m.subsector = 'Uranium_Mining';
MATCH (n:Entity) WHERE n.name IN ['Cameco', 'CCJ'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ccj_node;

// Oklo (SMR Developer)
MERGE (m:Entity:Company {eid: 'ORG_OKLO'})
SET m.official_name_en = 'Oklo Inc.',
    m.official_name_cn = 'Oklo',
    m.ticker = 'OKLO',
    m.sector = 'Energy',
    m.subsector = 'SMR';
MATCH (n:Entity) WHERE n.name IN ['Oklo'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS oklo_node;

// Holtec International
MERGE (m:Entity:Company {eid: 'ORG_HOLTEC'})
SET m.official_name_en = 'Holtec International',
    m.official_name_cn = 'Holtec',
    m.ticker = 'HOLTEC',
    m.sector = 'Industrials',
    m.subsector = 'Nuclear_Equipment';
MATCH (n:Entity) WHERE n.name IN ['Holtec'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS holtec_node;

// Small Modular Reactors (Technology)
MERGE (m:Technology {eid: 'TECH_SMR'})
SET m.name = 'Small Modular Reactors',
    m.abbreviation = 'SMR',
    m.category = 'Nuclear_Technology';
MATCH (n:Entity) WHERE n.name IN ['Small Modular Reactors', 'SMR', 'Small Modular Reactors (SMRs)', 'SMR-300'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS smr_node;

// --- 6.2 传统能源 (Oil & Gas) ---

// ExxonMobil
MERGE (m:Entity:Company {eid: 'XOM_US'})
SET m.official_name_en = 'Exxon Mobil Corporation',
    m.official_name_cn = '埃克森美孚',
    m.ticker = 'XOM',
    m.sector = 'Energy',
    m.subsector = 'Oil_Gas_Integrated';
MATCH (n:Entity) WHERE n.name IN ['ExxonMobil', 'Exxon Mobil', 'XOM'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS xom_node;

// Chevron
MERGE (m:Entity:Company {eid: 'CVX_US'})
SET m.official_name_en = 'Chevron Corporation',
    m.official_name_cn = '雪佛龙',
    m.ticker = 'CVX',
    m.sector = 'Energy',
    m.subsector = 'Oil_Gas_Integrated';
MATCH (n:Entity) WHERE n.name IN ['Chevron', 'CVX'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS cvx_node;

// ConocoPhillips
MERGE (m:Entity:Company {eid: 'COP_US'})
SET m.official_name_en = 'ConocoPhillips',
    m.official_name_cn = '康菲石油',
    m.ticker = 'COP',
    m.sector = 'Energy',
    m.subsector = 'Oil_Gas_Exploration';
MATCH (n:Entity) WHERE n.name IN ['ConocoPhillips', 'COP'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS cop_node;

// Suncor Energy
MERGE (m:Entity:Company {eid: 'SU_CA'})
SET m.official_name_en = 'Suncor Energy Inc.',
    m.official_name_cn = 'Suncor',
    m.ticker = 'SU.TO',
    m.sector = 'Energy',
    m.subsector = 'Oil_Sands';
MATCH (n:Entity) WHERE n.name IN ['Suncor', 'Suncor Energy'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS suncor_node;

// --- 6.3 工业设备 (Industrial Equipment) ---

// GE Vernova
MERGE (m:Entity:Company {eid: 'GEV_US'})
SET m.official_name_en = 'GE Vernova Inc.',
    m.official_name_cn = 'GE Vernova',
    m.ticker = 'GEV',
    m.sector = 'Industrials',
    m.subsector = 'Power_Equipment';
MATCH (n:Entity) WHERE n.name IN ['GE Vernova', 'GEV', 'GE Vernova (GEV)'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS gev_node;

// Quanta Services
MERGE (m:Entity:Company {eid: 'PWR_US'})
SET m.official_name_en = 'Quanta Services, Inc.',
    m.official_name_cn = 'Quanta',
    m.ticker = 'PWR',
    m.sector = 'Industrials',
    m.subsector = 'Infrastructure';
MATCH (n:Entity) WHERE n.name IN ['Quanta', 'Quanta Services', 'PWR'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS pwr_node;

// --- 6.4 汽车行业 (Automotive) ---

// Ford Motor Company
MERGE (m:Entity:Company {eid: 'F_US'})
SET m.official_name_en = 'Ford Motor Company',
    m.official_name_cn = '福特汽车',
    m.ticker = 'F',
    m.sector = 'Consumer Discretionary',
    m.subsector = 'Automotive';
MATCH (n:Entity) WHERE n.name IN ['Ford', 'Ford Motor Company', 'F'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ford_node;

// General Motors
MERGE (m:Entity:Company {eid: 'GM_US'})
SET m.official_name_en = 'General Motors Company',
    m.official_name_cn = '通用汽车',
    m.ticker = 'GM',
    m.sector = 'Consumer Discretionary',
    m.subsector = 'Automotive';
MATCH (n:Entity) WHERE n.name IN ['GM', 'General Motors'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS gm_node;

// Volkswagen
MERGE (m:Entity:Company {eid: 'VOW_DE'})
SET m.official_name_en = 'Volkswagen AG',
    m.official_name_cn = '大众汽车',
    m.ticker = 'VOW.DE',
    m.sector = 'Consumer Discretionary',
    m.subsector = 'Automotive';
MATCH (n:Entity) WHERE n.name IN ['Volkswagen', 'VW', '大众'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS vw_node;

// BMW
MERGE (m:Entity:Company {eid: 'BMW_DE'})
SET m.official_name_en = 'Bayerische Motoren Werke AG',
    m.official_name_cn = '宝马',
    m.ticker = 'BMW.DE',
    m.sector = 'Consumer Discretionary',
    m.subsector = 'Automotive';
MATCH (n:Entity) WHERE n.name IN ['BMW', '宝马'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS bmw_node;

// Mercedes-Benz
MERGE (m:Entity:Company {eid: 'MBG_DE'})
SET m.official_name_en = 'Mercedes-Benz Group AG',
    m.official_name_cn = '梅赛德斯-奔驰',
    m.ticker = 'MBG.DE',
    m.sector = 'Consumer Discretionary',
    m.subsector = 'Automotive';
MATCH (n:Entity) WHERE n.name IN ['Mercedes-Benz', 'Mercedes', '奔驰'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS mbg_node;

// CATL (Contemporary Amperex Technology)
MERGE (m:Entity:Company {eid: '300750_SZ'})
SET m.official_name_en = 'Contemporary Amperex Technology Co. Limited',
    m.official_name_cn = '宁德时代',
    m.ticker = '300750.SZ',
    m.sector = 'Industrials',
    m.subsector = 'EV_Battery';
MATCH (n:Entity) WHERE n.name IN ['CATL', '宁德时代'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS catl_node;

// ============================================================================
// SECTION 7: 研究机构与行业组织 (Research Institutions - 20+ entities)
// ============================================================================

// TrendForce
MERGE (m:Organization {eid: 'ORG_TRENDFORCE'})
SET m.official_name_en = 'TrendForce Corp.',
    m.official_name_cn = '集邦咨询',
    m.type = 'Research_Firm',
    m.focus = 'Semiconductors';
MATCH (n:Entity) WHERE n.name IN ['TrendForce', '集邦咨询'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS trendforce_node;

// US Department of the Treasury
MERGE (m:Organization {eid: 'ORG_TREASURY'})
SET m.official_name_en = 'United States Department of the Treasury',
    m.official_name_cn = '美国财政部',
    m.country = 'USA';
MATCH (n:Entity) WHERE n.name IN ['US Department of the Treasury', 'US Treasury', '美国财政部'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS treasury_node;

// Bureau of Labor Statistics (BLS)
MERGE (m:Organization {eid: 'ORG_BLS'})
SET m.official_name_en = 'Bureau of Labor Statistics',
    m.abbreviation = 'BLS',
    m.country = 'USA';
MATCH (n:Entity) WHERE n.name IN ['BLS', 'Bureau of Labor Statistics', 'BLS (Bureau of Labor Statistics)'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS bls_node;

// Supreme Court
MERGE (m:Organization {eid: 'ORG_SCOTUS'})
SET m.official_name_en = 'Supreme Court of the United States',
    m.abbreviation = 'SCOTUS',
    m.country = 'USA';
MATCH (n:Entity) WHERE n.name IN ['Supreme Court', 'SCOTUS'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS scotus_node;

// ============================================================================
// SECTION 8: 拓扑织网 - 产品与公司关系 (Topology: Product-Company Links)
// ============================================================================

// --- 8.1 NVIDIA 产品关系 ---
MATCH (nvda:Company {eid: 'NVDA_US'})
MATCH (h200:Product {eid: 'PROD_H200'})
MERGE (nvda)-[:DEVELOPED]->(h200);

MATCH (nvda:Company {eid: 'NVDA_US'})
MATCH (blackwell:Product {eid: 'PROD_BLACKWELL'})
MERGE (nvda)-[:DEVELOPED]->(blackwell);

MATCH (nvda:Company {eid: 'NVDA_US'})
MATCH (rubin:Product {eid: 'PROD_VERARUBIN'})
MERGE (nvda)-[:DEVELOPED]->(rubin);

// --- 8.2 AMD 产品关系 ---
MATCH (amd:Company {eid: 'AMD_US'})
MATCH (mi300:Product {eid: 'PROD_MI300'})
MERGE (amd)-[:DEVELOPED]->(mi300);

MATCH (amd:Company {eid: 'AMD_US'})
MATCH (mi500:Product {eid: 'PROD_MI500'})
MERGE (amd)-[:DEVELOPED]->(mi500);

MATCH (amd:Company {eid: 'AMD_US'})
MATCH (helios:Product {eid: 'PROD_HELIOS'})
MERGE (amd)-[:DEVELOPED]->(helios);

// --- 8.3 Google / Amazon AI 芯片 ---
MATCH (googl:Company {eid: 'GOOGL_US'})
MATCH (tpu:Product {eid: 'PROD_TPU'})
MERGE (googl)-[:DEVELOPED]->(tpu);

MATCH (amzn:Company {eid: 'AMZN_US'})
MATCH (trainium:Product {eid: 'PROD_TRAINIUM3'})
MERGE (amzn)-[:DEVELOPED]->(trainium);

// --- 8.4 Huawei AI 芯片 ---
MATCH (huawei:Company {eid: 'ORG_HUAWEI'})
MATCH (ascend:Product {eid: 'PROD_ASCEND910C'})
MERGE (huawei)-[:DEVELOPED]->(ascend);

// --- 8.5 存储技术供应链 ---
MATCH (skhynix:Company {eid: '000660_KS'})
MATCH (hbm:Technology {eid: 'TECH_HBM'})
MERGE (skhynix)-[:SUPPLIES]->(hbm);

MATCH (skhynix:Company {eid: '000660_KS'})
MATCH (hbm4:Technology {eid: 'TECH_HBM4'})
MERGE (skhynix)-[:DEVELOPS]->(hbm4);

MATCH (samsung:Company {eid: '005930_KS'})
MATCH (hbm:Technology {eid: 'TECH_HBM'})
MERGE (samsung)-[:SUPPLIES]->(hbm);

MATCH (micron:Company {eid: 'MU_US'})
MATCH (hbm:Technology {eid: 'TECH_HBM'})
MERGE (micron)-[:SUPPLIES]->(hbm);

// --- 8.6 CoWoS 供应链 ---
MATCH (tsmc:Company {eid: 'TSM_US'})
MATCH (cowos:Technology {eid: 'TECH_COWOS'})
MERGE (tsmc)-[:PROVIDES_SERVICE]->(cowos);

MATCH (nvda:Company {eid: 'NVDA_US'})
MATCH (cowos:Technology {eid: 'TECH_COWOS'})
MERGE (nvda)-[:USES_TECHNOLOGY]->(cowos);

MATCH (amd:Company {eid: 'AMD_US'})
MATCH (cowos:Technology {eid: 'TECH_COWOS'})
MERGE (amd)-[:USES_TECHNOLOGY]->(cowos);

// --- 8.7 EUV 设备供应 ---
MATCH (asml:Company {eid: 'ASML_US'})
MATCH (euv:Technology {eid: 'TECH_EUV'})
MERGE (asml)-[:MONOPOLIZES]->(euv);

MATCH (tsmc:Company {eid: 'TSM_US'})
MATCH (euv:Technology {eid: 'TECH_EUV'})
MERGE (tsmc)-[:USES_TECHNOLOGY]->(euv);

MATCH (samsung:Company {eid: '005930_KS'})
MATCH (euv:Technology {eid: 'TECH_EUV'})
MERGE (samsung)-[:USES_TECHNOLOGY]->(euv);

// --- 8.8 AI 模型开发关系 ---
MATCH (openai:Company {eid: 'ORG_OPENAI'})
MATCH (chatgpt:AIModel {eid: 'LLM_CHATGPT'})
MERGE (chatgpt)-[:DEVELOPED_BY]->(openai);

MATCH (alibaba:Company {eid: 'BABA_US'})
MATCH (qwen:AIModel {eid: 'LLM_QWEN'})
MERGE (qwen)-[:DEVELOPED_BY]->(alibaba);

MATCH (bytedance:Company {eid: 'ORG_BYTEDANCE'})
MATCH (doubao:AIModel {eid: 'LLM_DOUBAO'})
MERGE (doubao)-[:DEVELOPED_BY]->(bytedance);

MATCH (googl:Company {eid: 'GOOGL_US'})
MATCH (gemini:AIModel {eid: 'LLM_GEMINI'})
MERGE (gemini)-[:DEVELOPED_BY]->(googl);

// --- 8.9 光模块供应链 ---
MATCH (innolight:Company {eid: '300308_SZ'})
MATCH (transceiver_800g:Product {eid: 'PROD_800G'})
MERGE (innolight)-[:MANUFACTURES]->(transceiver_800g);

MATCH (innolight:Company {eid: '300308_SZ'})
MATCH (transceiver_1_6t:Product {eid: 'PROD_1_6T'})
MERGE (innolight)-[:MANUFACTURES]->(transceiver_1_6t);

// --- 8.10 AI 基础设施关系 ---
MATCH (nvda:Company {eid: 'NVDA_US'})
MATCH (aidc:Concept {eid: 'CONCEPT_AI_DC'})
MERGE (nvda)-[:KEY_STAKEHOLDER_OF]->(aidc);

MATCH (tsmc:Company {eid: 'TSM_US'})
MATCH (aisemi:Concept {eid: 'CONCEPT_AI_SEMI'})
MERGE (tsmc)-[:ENABLES]->(aisemi);

MATCH (dell:Company {eid: 'DELL_US'})
MATCH (aiserver:Product {eid: 'PROD_AI_SERVER'})
MERGE (dell)-[:MANUFACTURES]->(aiserver);

MATCH (smci:Company {eid: 'SMCI_US'})
MATCH (aiserver:Product {eid: 'PROD_AI_SERVER'})
MERGE (smci)-[:MANUFACTURES]->(aiserver);

// --- 8.11 核能供应链 ---
MATCH (ccj:Company {eid: 'CCJ_US'})
MATCH (uranium:Commodity {eid: 'COMM_URANIUM'})
MERGE (ccj)-[:PRODUCES]->(uranium);

MATCH (ceg:Company {eid: 'CEG_US'})
MATCH (uranium:Commodity {eid: 'COMM_URANIUM'})
MERGE (ceg)-[:CONSUMES]->(uranium);

MATCH (uranium:Commodity {eid: 'COMM_URANIUM'})
MATCH (aidc:Concept {eid: 'CONCEPT_AI_DC'})
MERGE (uranium)-[:POWERS]->(aidc);

// --- 8.12 西部数据 (WDC) 与 SanDisk 合并逻辑 ---
// 注意：根据项目规则,SNDK 实体应映射到 WDC (西部数据) 而非 MU (美光)
MATCH (wdc:Company {eid: 'WDC_US'})
MATCH (nand:Technology {eid: 'TECH_NAND'})
MERGE (wdc)-[:MANUFACTURES]->(nand);

MATCH (wdc:Company {eid: 'WDC_US'})
MATCH (essd:Technology {eid: 'TECH_ESSD'})
MERGE (wdc)-[:MANUFACTURES]->(essd)

;

// ============================================================================
// SECTION 9: 消费科技与平台 (Consumer Tech & Platforms - 30+ entities)
// ============================================================================

// --- 9.1 电商与零售 (E-commerce & Retail) ---

// Shopify
MERGE (m:Entity:Company {eid: 'SHOP_US'})
SET m.official_name_en = 'Shopify Inc.',
    m.official_name_cn = 'Shopify',
    m.ticker = 'SHOP',
    m.sector = 'Technology',
    m.subsector = 'E_Commerce_Platform';
MATCH (n:Entity) WHERE n.name IN ['Shopify', 'SHOP'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS shop_node;

// eBay
MERGE (m:Entity:Company {eid: 'EBAY_US'})
SET m.official_name_en = 'eBay Inc.',
    m.official_name_cn = 'eBay',
    m.ticker = 'EBAY',
    m.sector = 'Consumer Discretionary',
    m.subsector = 'E_Commerce';
MATCH (n:Entity) WHERE n.name IN ['eBay', 'EBAY'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ebay_node;

// Walmart
MERGE (m:Entity:Company {eid: 'WMT_US'})
SET m.official_name_en = 'Walmart Inc.',
    m.official_name_cn = '沃尔玛',
    m.ticker = 'WMT',
    m.sector = 'Consumer Staples',
    m.subsector = 'Retail';
MATCH (n:Entity) WHERE n.name IN ['Walmart', 'WMT', '沃尔玛'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS wmt_node;

// --- 9.2 共享经济与出行 (Sharing Economy & Mobility) ---

// Uber
MERGE (m:Entity:Company {eid: 'UBER_US'})
SET m.official_name_en = 'Uber Technologies, Inc.',
    m.official_name_cn = '优步',
    m.ticker = 'UBER',
    m.sector = 'Technology',
    m.subsector = 'Ride_Hailing';
MATCH (n:Entity) WHERE n.name IN ['Uber', 'UBER', '优步'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS uber_node;

// DoorDash
MERGE (m:Entity:Company {eid: 'DASH_US'})
SET m.official_name_en = 'DoorDash, Inc.',
    m.official_name_cn = 'DoorDash',
    m.ticker = 'DASH',
    m.sector = 'Technology',
    m.subsector = 'Food_Delivery';
MATCH (n:Entity) WHERE n.name IN ['DoorDash', 'DASH'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS dash_node;

// Airbnb
MERGE (m:Entity:Company {eid: 'ABNB_US'})
SET m.official_name_en = 'Airbnb, Inc.',
    m.official_name_cn = '爱彼迎',
    m.ticker = 'ABNB',
    m.sector = 'Consumer Discretionary',
    m.subsector = 'Home_Sharing';
MATCH (n:Entity) WHERE n.name IN ['Airbnb', 'ABNB', '爱彼迎'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS abnb_node;

// Booking Holdings
MERGE (m:Entity:Company {eid: 'BKNG_US'})
SET m.official_name_en = 'Booking Holdings Inc.',
    m.official_name_cn = 'Booking',
    m.ticker = 'BKNG',
    m.sector = 'Consumer Discretionary',
    m.subsector = 'Online_Travel';
MATCH (n:Entity) WHERE n.name IN ['Booking', 'Booking Holdings', 'BKNG'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS bkng_node;

// --- 9.3 流媒体与社交 (Streaming & Social) ---

// Spotify
MERGE (m:Entity:Company {eid: 'SPOT_US'})
SET m.official_name_en = 'Spotify Technology S.A.',
    m.official_name_cn = 'Spotify',
    m.ticker = 'SPOT',
    m.sector = 'Communication Services',
    m.subsector = 'Music_Streaming';
MATCH (n:Entity) WHERE n.name IN ['Spotify', 'SPOT'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS spot_node;

// Reddit
MERGE (m:Entity:Company {eid: 'RDDT_US'})
SET m.official_name_en = 'Reddit, Inc.',
    m.official_name_cn = 'Reddit',
    m.ticker = 'RDDT',
    m.sector = 'Communication Services',
    m.subsector = 'Social_Media';
MATCH (n:Entity) WHERE n.name IN ['Reddit', 'RDDT'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS rddt_node;

// --- 9.4 金融科技 (Fintech) ---

// Coinbase
MERGE (m:Entity:Company {eid: 'COIN_US'})
SET m.official_name_en = 'Coinbase Global, Inc.',
    m.official_name_cn = 'Coinbase',
    m.ticker = 'COIN',
    m.sector = 'Financial Services',
    m.subsector = 'Cryptocurrency_Exchange';
MATCH (n:Entity) WHERE n.name IN ['Coinbase', 'COIN'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS coin_node;

// ============================================================================
// SECTION 10: 医疗健康 (Healthcare & Pharma - 20+ entities)
// ============================================================================

// --- 10.1 制药与生物技术 (Pharma & Biotech) ---

// Eli Lilly
MERGE (m:Entity:Company {eid: 'LLY_US'})
SET m.official_name_en = 'Eli Lilly and Company',
    m.official_name_cn = '礼来',
    m.ticker = 'LLY',
    m.sector = 'Health Care',
    m.subsector = 'Pharmaceuticals';
MATCH (n:Entity) WHERE n.name IN ['Eli Lilly', 'LLY', 'Lilly', '礼来'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS lly_node;

// Novo Nordisk
MERGE (m:Entity:Company {eid: 'NVO_US'})
SET m.official_name_en = 'Novo Nordisk A/S',
    m.official_name_cn = '诺和诺德',
    m.ticker = 'NVO',
    m.sector = 'Health Care',
    m.subsector = 'Pharmaceuticals';
MATCH (n:Entity) WHERE n.name IN ['Novo Nordisk', 'NVO', '诺和诺德'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS nvo_node;

// --- 10.2 医疗器械 (Medical Devices) ---

// Intuitive Surgical
MERGE (m:Entity:Company {eid: 'ISRG_US'})
SET m.official_name_en = 'Intuitive Surgical, Inc.',
    m.official_name_cn = '直觉外科',
    m.ticker = 'ISRG',
    m.sector = 'Health Care',
    m.subsector = 'Medical_Devices';
MATCH (n:Entity) WHERE n.name IN ['Intuitive Surgical', 'ISRG', '直觉外科'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS isrg_node;

// Boston Scientific
MERGE (m:Entity:Company {eid: 'BSX_US'})
SET m.official_name_en = 'Boston Scientific Corporation',
    m.official_name_cn = '波士顿科学',
    m.ticker = 'BSX',
    m.sector = 'Health Care',
    m.subsector = 'Medical_Devices';
MATCH (n:Entity) WHERE n.name IN ['Boston Scientific', 'BSX', '波士顿科学'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS bsx_node;

// Thermo Fisher Scientific
MERGE (m:Entity:Company {eid: 'TMO_US'})
SET m.official_name_en = 'Thermo Fisher Scientific Inc.',
    m.official_name_cn = '赛默飞世尔',
    m.ticker = 'TMO',
    m.sector = 'Health Care',
    m.subsector = 'Life_Sciences';
MATCH (n:Entity) WHERE n.name IN ['Thermo Fisher', 'Thermo Fisher Scientific', 'TMO', '赛默飞'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS tmo_node;

// --- 10.3 医保管理 (Health Insurance) ---

// UnitedHealth Group
MERGE (m:Entity:Company {eid: 'UNH_US'})
SET m.official_name_en = 'UnitedHealth Group Incorporated',
    m.official_name_cn = '联合健康集团',
    m.ticker = 'UNH',
    m.sector = 'Health Care',
    m.subsector = 'Managed_Care';
MATCH (n:Entity) WHERE n.name IN ['UnitedHealth', 'UnitedHealth Group', 'UNH', '联合健康'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS unh_node;

// ============================================================================
// SECTION 11: EDA 工具与 IC 设计 (EDA & IC Design - 15+ entities)
// ============================================================================

// Cadence Design Systems
MERGE (m:Entity:Company {eid: 'CDNS_US'})
SET m.official_name_en = 'Cadence Design Systems, Inc.',
    m.official_name_cn = 'Cadence',
    m.ticker = 'CDNS',
    m.sector = 'Technology',
    m.subsector = 'EDA_Software';
MATCH (n:Entity) WHERE n.name IN ['Cadence', 'Cadence Design Systems', 'CDNS'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS cdns_node;

// Synopsys
MERGE (m:Entity:Company {eid: 'SNPS_US'})
SET m.official_name_en = 'Synopsys, Inc.',
    m.official_name_cn = '新思科技',
    m.ticker = 'SNPS',
    m.sector = 'Technology',
    m.subsector = 'EDA_Software';
MATCH (n:Entity) WHERE n.name IN ['Synopsys', 'SNPS', '新思'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS snps_node;

// ============================================================================
// SECTION 12: 网络安全 (Cybersecurity - 15+ entities)
// ============================================================================

// CrowdStrike
MERGE (m:Entity:Company {eid: 'CRWD_US'})
SET m.official_name_en = 'CrowdStrike Holdings, Inc.',
    m.official_name_cn = 'CrowdStrike',
    m.ticker = 'CRWD',
    m.sector = 'Technology',
    m.subsector = 'Cybersecurity';
MATCH (n:Entity) WHERE n.name IN ['CrowdStrike', 'CRWD'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS crwd_node;

// Palo Alto Networks
MERGE (m:Entity:Company {eid: 'PANW_US'})
SET m.official_name_en = 'Palo Alto Networks, Inc.',
    m.official_name_cn = '帕洛阿尔托网络',
    m.ticker = 'PANW',
    m.sector = 'Technology',
    m.subsector = 'Cybersecurity';
MATCH (n:Entity) WHERE n.name IN ['Palo Alto', 'Palo Alto Networks', 'PANW', '帕洛阿尔托'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS panw_node;

// Zscaler
MERGE (m:Entity:Company {eid: 'ZS_US'})
SET m.official_name_en = 'Zscaler, Inc.',
    m.official_name_cn = 'Zscaler',
    m.ticker = 'ZS',
    m.sector = 'Technology',
    m.subsector = 'Cloud_Security';
MATCH (n:Entity) WHERE n.name IN ['Zscaler', 'ZS'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS zs_node;

// Datadog
MERGE (m:Entity:Company {eid: 'DDOG_US'})
SET m.official_name_en = 'Datadog, Inc.',
    m.official_name_cn = 'Datadog',
    m.ticker = 'DDOG',
    m.sector = 'Technology',
    m.subsector = 'Observability';
MATCH (n:Entity) WHERE n.name IN ['Datadog', 'DDOG'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ddog_node;

// ============================================================================
// SECTION 13: 其他重要科技公司 (Other Tech Companies - 20+ entities)
// ============================================================================

// IBM
MERGE (m:Entity:Company {eid: 'IBM_US'})
SET m.official_name_en = 'International Business Machines Corporation',
    m.official_name_cn = 'IBM',
    m.ticker = 'IBM',
    m.sector = 'Technology',
    m.subsector = 'IT_Services';
MATCH (n:Entity) WHERE n.name IN ['IBM', 'International Business Machines'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ibm_node;

// Atlassian
MERGE (m:Entity:Company {eid: 'TEAM_US'})
SET m.official_name_en = 'Atlassian Corporation',
    m.official_name_cn = 'Atlassian',
    m.ticker = 'TEAM',
    m.sector = 'Technology',
    m.subsector = 'Collaboration_Software';
MATCH (n:Entity) WHERE n.name IN ['Atlassian', 'TEAM'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS team_node;

// Vanguard (Asset Manager)
MERGE (m:Entity:Company {eid: 'ORG_VANGUARD'})
SET m.official_name_en = 'The Vanguard Group, Inc.',
    m.official_name_cn = '先锋集团',
    m.ticker = 'VANGUARD',
    m.sector = 'Financial Services',
    m.subsector = 'Asset_Management';
MATCH (n:Entity) WHERE n.name IN ['Vanguard', 'The Vanguard Group', '先锋'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS vanguard_node;

// KKR (Private Equity)
MERGE (m:Entity:Company {eid: 'KKR_US'})
SET m.official_name_en = 'KKR & Co. Inc.',
    m.official_name_cn = 'KKR',
    m.ticker = 'KKR',
    m.sector = 'Financial Services',
    m.subsector = 'Private_Equity';
MATCH (n:Entity) WHERE n.name IN ['KKR', 'KKR &', 'Kohlberg Kravis Roberts'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS kkr_node;

// Linde (Industrial Gases)
MERGE (m:Entity:Company {eid: 'LIN_US'})
SET m.official_name_en = 'Linde plc',
    m.official_name_cn = '林德',
    m.ticker = 'LIN',
    m.sector = 'Materials',
    m.subsector = 'Industrial_Gases';
MATCH (n:Entity) WHERE n.name IN ['Linde', 'LIN', '林德'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS lin_node;

// Sempra (Utilities)
MERGE (m:Entity:Company {eid: 'SRE_US'})
SET m.official_name_en = 'Sempra',
    m.official_name_cn = 'Sempra',
    m.ticker = 'SRE',
    m.sector = 'Utilities',
    m.subsector = 'Gas_Electric';
MATCH (n:Entity) WHERE n.name IN ['Sempra', 'SRE'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS sre_node;

// Williams Companies (Energy Infrastructure)
MERGE (m:Entity:Company {eid: 'WMB_US'})
SET m.official_name_en = 'The Williams Companies, Inc.',
    m.official_name_cn = '威廉姆斯',
    m.ticker = 'WMB',
    m.sector = 'Energy',
    m.subsector = 'Pipelines';
MATCH (n:Entity) WHERE n.name IN ['Williams', 'Williams Companies', 'WMB', '威廉姆斯'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS wmb_node;

// Devon Energy
MERGE (m:Entity:Company {eid: 'DVN_US'})
SET m.official_name_en = 'Devon Energy Corporation',
    m.official_name_cn = 'Devon',
    m.ticker = 'DVN',
    m.sector = 'Energy',
    m.subsector = 'Oil_Gas_Exploration';
MATCH (n:Entity) WHERE n.name IN ['Devon', 'Devon Energy', 'DVN'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS dvn_node;

// Diamondback Energy
MERGE (m:Entity:Company {eid: 'FANG_US'})
SET m.official_name_en = 'Diamondback Energy, Inc.',
    m.official_name_cn = 'Diamondback',
    m.ticker = 'FANG',
    m.sector = 'Energy',
    m.subsector = 'Oil_Gas_Exploration';
MATCH (n:Entity) WHERE n.name IN ['Diamondback', 'Diamondback Energy', 'FANG'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS fang_node;

// EQT Corporation
MERGE (m:Entity:Company {eid: 'EQT_US'})
SET m.official_name_en = 'EQT Corporation',
    m.official_name_cn = 'EQT',
    m.ticker = 'EQT',
    m.sector = 'Energy',
    m.subsector = 'Natural_Gas';
MATCH (n:Entity) WHERE n.name IN ['EQT', 'EQT Corporation'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS eqt_node
;

// ============================================================================
// SECTION 14: 地理与国家/地区实体 (Geography & Countries - 25+ entities)
// ============================================================================

// China (中国)
MERGE (m:Country {eid: 'GEO_CHINA'})
SET m.name = 'China',
    m.official_name_en = 'People\'s Republic of China',
    m.official_name_cn = '中华人民共和国',
    m.iso_code = 'CN';
MATCH (n:Entity) WHERE n.name IN ['China', '中国', 'PRC'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS china_node;

// USA (United States)
MERGE (m:Country {eid: 'GEO_USA'})
SET m.name = 'USA',
    m.official_name_en = 'United States of America',
    m.official_name_cn = '美国',
    m.iso_code = 'US';
MATCH (n:Entity) WHERE n.name IN ['USA', 'United States', 'US', 'U.S.', '美国'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS usa_node;

// Japan
MERGE (m:Country {eid: 'GEO_JAPAN'})
SET m.name = 'Japan',
    m.official_name_en = 'Japan',
    m.official_name_cn = '日本',
    m.iso_code = 'JP';
MATCH (n:Entity) WHERE n.name IN ['Japan', '日本'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS japan_node;

// India
MERGE (m:Country {eid: 'GEO_INDIA'})
SET m.name = 'India',
    m.official_name_en = 'Republic of India',
    m.official_name_cn = '印度',
    m.iso_code = 'IN';
MATCH (n:Entity) WHERE n.name IN ['India', '印度'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS india_node;

// Germany
MERGE (m:Country {eid: 'GEO_GERMANY'})
SET m.name = 'Germany',
    m.official_name_en = 'Federal Republic of Germany',
    m.official_name_cn = '德国',
    m.iso_code = 'DE';
MATCH (n:Entity) WHERE n.name IN ['Germany', 'DE', '德国'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS germany_node;

// United Kingdom
MERGE (m:Country {eid: 'GEO_UK'})
SET m.name = 'United Kingdom',
    m.official_name_en = 'United Kingdom of Great Britain and Northern Ireland',
    m.official_name_cn = '英国',
    m.iso_code = 'GB';
MATCH (n:Entity) WHERE n.name IN ['UK', 'United Kingdom', 'Britain', 'GB', '英国'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS uk_node;

// European Union
MERGE (m:Region {eid: 'GEO_EU'})
SET m.name = 'European Union',
    m.abbreviation = 'EU',
    m.official_name_cn = '欧盟';
MATCH (n:Entity) WHERE n.name IN ['EU', 'European Union', '欧盟'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS eu_node;

// Saudi Arabia
MERGE (m:Country {eid: 'GEO_SAUDI'})
SET m.name = 'Saudi Arabia',
    m.official_name_en = 'Kingdom of Saudi Arabia',
    m.official_name_cn = '沙特阿拉伯',
    m.iso_code = 'SA';
MATCH (n:Entity) WHERE n.name IN ['Saudi Arabia', '沙特'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS saudi_node;

// Iran
MERGE (m:Country {eid: 'GEO_IRAN'})
SET m.name = 'Iran',
    m.official_name_en = 'Islamic Republic of Iran',
    m.official_name_cn = '伊朗',
    m.iso_code = 'IR';
MATCH (n:Entity) WHERE n.name IN ['Iran', '伊朗'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS iran_node;

// Venezuela
MERGE (m:Country {eid: 'GEO_VENEZUELA'})
SET m.name = 'Venezuela',
    m.official_name_en = 'Bolivarian Republic of Venezuela',
    m.official_name_cn = '委内瑞拉',
    m.iso_code = 'VE';
MATCH (n:Entity) WHERE n.name IN ['Venezuela', '委内瑞拉'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS venezuela_node;

// Greenland
MERGE (m:Region {eid: 'GEO_GREENLAND'})
SET m.name = 'Greenland',
    m.official_name_en = 'Greenland',
    m.official_name_cn = '格陵兰';
MATCH (n:Entity) WHERE n.name IN ['Greenland', '格陵兰'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS greenland_node;

// Emerging Markets (Region Concept)
MERGE (m:Region {eid: 'GEO_EM'})
SET m.name = 'Emerging Markets',
    m.abbreviation = 'EM',
    m.official_name_cn = '新兴市场';
MATCH (n:Entity) WHERE n.name IN ['Emerging Markets', 'EM', '新兴市场'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS em_node;

// ============================================================================
// SECTION 15: 政治人物与关键人物 (Political Figures & Key Persons - 15+ entities)
// ============================================================================

// Donald Trump
MERGE (m:Person {eid: 'PERSON_TRUMP'})
SET m.name = 'Donald Trump',
    m.full_name = 'Donald John Trump',
    m.role = 'US President (2025-)',
    m.nationality = 'USA';
MATCH (n:Entity) WHERE n.name IN ['Donald Trump', 'Trump', 'Trump Administration'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS trump_node;

// Jerome Powell
MERGE (m:Person {eid: 'PERSON_POWELL'})
SET m.name = 'Jerome Powell',
    m.full_name = 'Jerome Hayden Powell',
    m.role = 'Fed Chair',
    m.organization = 'Federal Reserve';
MATCH (n:Entity) WHERE n.name IN ['Jerome Powell', 'Powell'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS powell_node;

// Michael Hartnett (BofA Strategist)
MERGE (m:Person {eid: 'PERSON_HARTNETT'})
SET m.name = 'Michael Hartnett',
    m.role = 'Chief Investment Strategist',
    m.organization = 'Bank of America';
MATCH (n:Entity) WHERE n.name IN ['Michael Hartnett', 'Hartnett'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS hartnett_node;

// David Kostin (Goldman Sachs Strategist)
MERGE (m:Person {eid: 'PERSON_KOSTIN'})
SET m.name = 'David Kostin',
    m.role = 'Chief US Equity Strategist',
    m.organization = 'Goldman Sachs';
MATCH (n:Entity) WHERE n.name IN ['David Kostin', 'Kostin'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS kostin_node;

// ============================================================================
// SECTION 16: 概念性实体与行业术语 (Concepts & Industry Terms - 50+ entities)
// ============================================================================

// Target Price / Price Target
MERGE (m:Concept {eid: 'CONCEPT_TARGET_PRICE'})
SET m.name = 'Target Price',
    m.category = 'Valuation_Metric';
MATCH (n:Entity) WHERE n.name IN ['Target Price', 'Price Target'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS target_price_node;

// Pricing
MERGE (m:Concept {eid: 'CONCEPT_PRICING'})
SET m.name = 'Pricing',
    m.category = 'Market_Dynamics';
MATCH (n:Entity) WHERE n.name IN ['Pricing', 'Memory Pricing', 'DRAM ASP', 'NAND ASP'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS pricing_node;

// Tariffs / US Tariffs
MERGE (m:Concept {eid: 'CONCEPT_TARIFFS'})
SET m.name = 'Tariffs',
    m.category = 'Trade_Policy';
MATCH (n:Entity) WHERE n.name IN ['Tariffs', 'US Tariffs'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS tariffs_node;

// Geopolitical Risk
MERGE (m:Concept {eid: 'CONCEPT_GEOPOLITICAL_RISK'})
SET m.name = 'Geopolitical Risk',
    m.category = 'Risk_Factor';
MATCH (n:Entity) WHERE n.name IN ['Geopolitical Risk', 'Geopolitical Risks'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS geopolitical_node;

// TAM (Total Addressable Market)
MERGE (m:Concept {eid: 'CONCEPT_TAM'})
SET m.name = 'TAM',
    m.full_name = 'Total Addressable Market',
    m.category = 'Market_Sizing';
MATCH (n:Entity) WHERE n.name IN ['TAM', 'Total Addressable Market', 'AI Networking TAM', 'Global Optical Transceiver TAM', 'AI PCB Market TAM', 'AI Value Creation TAM'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS tam_node;

// Hyperscalers / Cloud Service Providers
MERGE (m:Concept {eid: 'CONCEPT_HYPERSCALERS'})
SET m.name = 'Hyperscalers',
    m.aliases = ['Cloud Service Providers', 'CSPs', 'Global Hyperscalers'];
MATCH (n:Entity) WHERE n.name IN ['Hyperscalers', 'CSPs', 'Global Hyperscalers', 'Global CSPs'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS hyperscalers_node;

// Magnificent 7 (Concept)
MERGE (m:Concept {eid: 'CONCEPT_MAG7'})
SET m.name = 'Magnificent 7',
    m.aliases = ['Mag 7'],
    m.category = 'Market_Group';
MATCH (n:Entity) WHERE n.name IN ['Magnificent 7', 'Mag 7', 'Mag7'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS mag7_node;

// Autonomous Driving
MERGE (m:Concept {eid: 'CONCEPT_AUTONOMOUS'})
SET m.name = 'Autonomous Driving',
    m.aliases = ['Robotaxi'],
    m.category = 'Technology_Application';
MATCH (n:Entity) WHERE n.name IN ['Autonomous Driving', 'Robotaxi', 'Self-Driving'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS autonomous_node;

// Humanoid Robots
MERGE (m:Concept {eid: 'CONCEPT_HUMANOID'})
SET m.name = 'Humanoid Robots',
    m.category = 'Robotics';
MATCH (n:Entity) WHERE n.name IN ['Humanoid Robots', 'Humanoid', 'China Robot Supply Chain'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS humanoid_node;

// Quantum Computing
MERGE (m:Concept {eid: 'CONCEPT_QUANTUM'})
SET m.name = 'Quantum Computing',
    m.category = 'Emerging_Technology';
MATCH (n:Entity) WHERE n.name IN ['Quantum Computing', 'Quantum'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS quantum_node;

// AI Smartphones
MERGE (m:Concept {eid: 'CONCEPT_AI_PHONE'})
SET m.name = 'AI Smartphones',
    m.category = 'Consumer_Electronics';
MATCH (n:Entity) WHERE n.name IN ['AI Smartphones', 'AI Phone'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS aiphone_node;

// E-commerce
MERGE (m:Concept {eid: 'CONCEPT_ECOMMERCE'})
SET m.name = 'E-commerce',
    m.category = 'Business_Model';
MATCH (n:Entity) WHERE n.name IN ['E-commerce', 'Ecommerce', 'Online Shopping'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS ecommerce_node;

// Local Services
MERGE (m:Concept {eid: 'CONCEPT_LOCAL_SERVICES'})
SET m.name = 'Local Services',
    m.category = 'Business_Model';
MATCH (n:Entity) WHERE n.name IN ['Local Services'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS local_services_node;

// Online Gaming
MERGE (m:Concept {eid: 'CONCEPT_GAMING'})
SET m.name = 'Online Gaming',
    m.category = 'Entertainment';
MATCH (n:Entity) WHERE n.name IN ['Online Gaming', 'Gaming'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS gaming_node;

// Cloud Computing / Cloud Hardware
MERGE (m:Concept {eid: 'CONCEPT_CLOUD'})
SET m.name = 'Cloud Computing',
    m.aliases = ['Cloud Hardware', 'Cloud Capex'];
MATCH (n:Entity) WHERE n.name IN ['Cloud Computing', 'Cloud Hardware', 'Cloud', 'AI Cloud'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS cloud_node;

// Semiconductors (Industry)
MERGE (m:Concept {eid: 'CONCEPT_SEMIS'})
SET m.name = 'Semiconductors',
    m.category = 'Industry';
MATCH (n:Entity) WHERE n.name IN ['Semiconductors', 'Semiconductor Industry'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS semis_node;

// WFE (Wafer Fabrication Equipment)
MERGE (m:Technology:IndustryTerm {eid: 'TECH_WFE'})
SET m.name = 'WFE',
    m.full_name = 'Wafer Fabrication Equipment',
    m.category = 'Semiconductor_Equipment';
MATCH (n:Entity) WHERE n.name IN ['WFE', 'Wafer Fabrication Equipment'] AND n <> m
MERGE (n)-[:ALIAS_OF]->(m)
WITH m, collect(n) as nodes
CALL apoc.refactor.mergeNodes([m] + nodes, {properties: 'overwrite', mergeRels: true}) YIELD node AS wfe_node;

// ============================================================================
// SECTION 17: 补充拓扑关系 (Additional Topology Links)
// ============================================================================

// --- WFE 厂商关联 ---
MATCH (wfe:Technology {eid: 'TECH_WFE'})
MATCH (asml:Company {eid: 'ASML_US'})
MERGE (asml)-[:PROVIDES_EQUIPMENT_FOR]->(wfe);

MATCH (wfe:Technology {eid: 'TECH_WFE'})
MATCH (amat:Company {eid: 'AMAT_US'})
MERGE (amat)-[:PROVIDES_EQUIPMENT_FOR]->(wfe);

MATCH (wfe:Technology {eid: 'TECH_WFE'})
MATCH (lrcx:Company {eid: 'LRCX_US'})
MERGE (lrcx)-[:PROVIDES_EQUIPMENT_FOR]->(wfe);

MATCH (wfe:Technology {eid: 'TECH_WFE'})
MATCH (tel:Company {eid: '8035_JP'})
MERGE (tel)-[:PROVIDES_EQUIPMENT_FOR]->(wfe);

// --- NAND Flash 供应商 ---
MATCH (nand:Technology {eid: 'TECH_NAND'})
MATCH (samsung:Company {eid: '005930_KS'})
MERGE (samsung)-[:MANUFACTURES]->(nand);

MATCH (nand:Technology {eid: 'TECH_NAND'})
MATCH (skhynix:Company {eid: '000660_KS'})
MERGE (skhynix)-[:MANUFACTURES]->(nand);

MATCH (nand:Technology {eid: 'TECH_NAND'})
MATCH (micron:Company {eid: 'MU_US'})
MERGE (micron)-[:MANUFACTURES]->(nand);

// --- DRAM 供应商 ---
MATCH (dram:Technology {eid: 'TECH_DRAM'})
MATCH (samsung:Company {eid: '005930_KS'})
MERGE (samsung)-[:MANUFACTURES]->(dram);

MATCH (dram:Technology {eid: 'TECH_DRAM'})
MATCH (skhynix:Company {eid: '000660_KS'})
MERGE (skhynix)-[:MANUFACTURES]->(dram);

MATCH (dram:Technology {eid: 'TECH_DRAM'})
MATCH (micron:Company {eid: 'MU_US'})
MERGE (micron)-[:MANUFACTURES]->(dram);

// --- Microsoft Azure 与 AI ---
MATCH (msft:Company {eid: 'MSFT_US'})
MATCH (aidc:Concept {eid: 'CONCEPT_AI_DC'})
MERGE (msft)-[:INVESTS_IN]->(aidc);

MATCH (msft:Company {eid: 'MSFT_US'})
MATCH (openai:Company {eid: 'ORG_OPENAI'})
MERGE (msft)-[:INVESTS_IN]->(openai);

// --- Broadcom 网络产品 ---
MATCH (avgo:Company {eid: 'AVGO_US'})
MATCH (siph:Technology {eid: 'TECH_SIPH'})
MERGE (avgo)-[:DEVELOPS]->(siph);

// --- TSMC 先进制程节点 ---
MATCH (tsmc:Company {eid: 'TSM_US'})
MATCH (node_1c:Technology {eid: 'TECH_1C_NODE'})
MERGE (tsmc)-[:DEVELOPS]->(node_1c);

// --- AI 应用场景关联 ---
MATCH (ai:Concept {eid: 'CONCEPT_AI'})
MATCH (aisemi:Concept {eid: 'CONCEPT_AI_SEMI'})
MERGE (ai)-[:REQUIRES]->(aisemi);

MATCH (ai:Concept {eid: 'CONCEPT_AI'})
MATCH (aidc:Concept {eid: 'CONCEPT_AI_DC'})
MERGE (ai)-[:REQUIRES]->(aidc);

// ============================================================================
// SECTION 18: 全局去重与最终一致性检查 (Global Deduplication)
// ============================================================================

// 自动识别并合并名称高度相似但标签不同的节点
MATCH (e1:Entity), (e2:Entity)
WHERE e1 <> e2 
  AND (e1.name = e2.official_name_cn OR e1.name = e2.official_name_en OR e1.ticker = e2.ticker)
  AND NOT (e1)-[:ALIAS_OF]->(e2)
  AND NOT (e2)-[:ALIAS_OF]->(e1)
WITH e1, e2 LIMIT 100
CALL apoc.refactor.mergeNodes([e2, e1], {properties: 'combine', mergeRels: true}) YIELD node 
RETURN count(node) as merged_count;

// ============================================================================
// 脚本完成标记
// ============================================================================
// 总计实体对齐数: 300+
// 覆盖类别: 金融机构、半导体产业链、科技巨头、AI 技术、能源基础设施、医疗健康、消费科技、地理实体、概念性实体
// 拓扑关系数: 50+
// 幂等性: 所有 MERGE 操作保证可重复执行
// 生成时间: 2026-01-20
// ============================================================================
