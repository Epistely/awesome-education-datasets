# Evidence and limitations · 核查依据与限制

[English](../README.md) · [中文](../README.zh-CN.md) · 2026-12-20

## Data access · 数据获取

Each record links to evidence for the data source, measure, context, access terms, fees and supplementary material. In the [source log](source-log.csv), “index” means that only indexed text was available. Check the provider’s agreement for the exact product and file before analysis. This catalogue distributes no participant data.

[来源台账](source-log.csv)按入口、测量、背景、条款、费用及补充资料记录依据。index 表示仅取得索引文本。分析前请核对具体产品和文件对应的协议。目录不分发受访者记录。

|Study|What to verify|使用前核对|
|---|---|---|
|CFPS 2022|Confirm the registration agreement and current public-file fees. The notice on free applications dates from 2022.|核对注册协议与公开库现行费用。免费申请说明来自 2022 年。|
|CLHLS 1998–2018 V2|Confirm user group eligibility, terms and fees for the selected longitudinal archive. A waiver field alone cannot establish access to restricted files.|按纵向文件核实用户组资格、协议及费用。不能单凭页面上的许可字段判断受限文件权限。|

See [educational attainment in three Chinese surveys](china.md) for coding examples and differences between longitudinal and cross-sectional products.

[中国调查测量说明](china.md)列出了编码示例以及纵向包与横截面文件的区别。

## Verification · 核查方法

The [publication table](publication-audit.csv) compares identifiers and normalised titles for 30 papers against Crossref. A match does not establish identical samples, waves or variable definitions. See the [study-specific notes](../data/references.csv).

[文献核查表](publication-audit.csv)记录 30 篇论文的 DOI 和规范化题名比对。匹配结果不能证明各研究使用相同样本、轮次或变量，详见[逐篇说明](../data/references.csv)。

The [link snapshot](link-audit.csv) records transport results for the listed URLs. A response does not prove access to a file. The check stops at identity services, non-HTTPS redirects and verification pages. CSSD links are reserved for manual review. Two DOI resolvers remain in the monitoring list while article titles link directly to their publishers.

[外链快照](link-audit.csv)记录所列地址的网络检查结果。收到响应不代表获得文件权限。遇到身份服务、非加密跳转或验证页时停止跟随。CSSD 站点保留人工核查。两篇论文已链接出版方页面，仍保留 DOI 解析监测。

## PISA 2025

The [OECD database](https://www.oecd.org/en/data/datasets/pisa-2025-database.html) lists public SAS and SPSS files, questionnaires and a codebook. The technical report is a draft. The catalogue's school belonging example and selected paper use PISA 2022. The link snapshot records the 2025 page as page-extract because its content was reviewed separately from the automated run.

[OECD 数据库](https://www.oecd.org/en/data/datasets/pisa-2025-database.html)列出 SAS 和 SPSS 公开数据、问卷与代码本，技术报告尚为初稿。目录中的学校归属感示例与代表论文仍对应 2022 年。2025 页面正文单独核查，在外链快照中记为 page-extract。
