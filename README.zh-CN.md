<a id="directory"></a>

![Epistely](assets/banner.svg)

# 全球教育研究数据库精选

[English](README.md) · 简体中文 · [参与维护](CONTRIBUTING.md) · [版本记录](CHANGELOG.md) · [v1.0.0](VERSION)

收录教育学、心理学与社会科学领域的 **30 个研究项目和统计系列**。每个条目从一个研究问题出发，列明数据版本、测量依据、获取条件和一篇代表文献。

[目录 CSV](data/catalog.csv) · [论文与 DOI](data/references.csv) · [离线检索](catalog.html) · [JSON](data/catalog.json) · [字段规范](data/schema.json)

## 按研究类型浏览

[标准化测评](#cat-assessment) · [专题调查](#cat-survey) · [纵向追踪](#cat-panel) · [行政与机构记录](#cat-admin) · [干预试验](#cat-trial) · [学习日志](#cat-log) · [统计指标](#cat-indicator)

点击下表的项目简称可查看详细说明。下载 HTML 文件并用浏览器打开，即可按主题、变量或 DOI 检索。

## 从研究问题出发

|研究问题|推荐入口|分析前核对|
|---|---|---|
|学生如何感知学校归属感？|[PISA 2022](#ds-pisa)|核对 BELONG 指数与抽样权重。[PISA 2025 数据](https://www.oecd.org/en/data/datasets/pisa-2025-database.html)|
|中国调查如何测量教育经历？|[CFPS](#ds-cfps) · [CGSS](#ds-cgss) · [CLHLS](#ds-clhls)|比较[已完成年限、最高就读层次与年限分组](docs/china.md)。|
|学习者何时使用课程资源？|[OULAD](#ds-oulad)|每日点击次数反映互动频次，无法直接推算学习时长。|

**分析前**　核对版本、研究对象、记录单位、字段名、缺失码和权重。示例论文可能使用不同样本。参见[编辑规范](docs/standards.md)和[来源台账](docs/source-log.csv)。

**获取与使用**　未说明费用不等于免费。[CFPS](#ds-cfps) 和 [CLHLS](#ds-clhls) 的现行协议仍需核实。获准分析数据不代表可以再次分发。

<a id="cat-assessment"></a>

## 标准化测评 · 6

|项目|选定版本|测量示例|获取方式|费用|
|---|---|---|---|---|
|[PISA](#ds-pisa)|2022|学校归属感|直接下载|明确免费|
|[TIMSS](#ds-timss)|2023 · G4 · Ed. 1|数学水平基准|直接下载|明确免费|
|[PIRLS](#ds-pirls)|2021 · Ed. 2|整体阅读素养|直接下载|明确免费|
|[ICCS](#ds-iccs)|2022 · Ed. 2|公民知识|直接下载|未见收费说明|
|[ICILS](#ds-icils)|2023 · Ed. 2|计算机与信息素养|直接下载|未见收费说明|
|[PIAAC](#ds-piaac)|2023 · Cycle 2|成人读写素养|直接下载|明确免费|

<a id="cat-survey"></a>

## 专题调查 · 5

|项目|选定版本|测量示例|获取方式|费用|
|---|---|---|---|---|
|[TALIS](#ds-talis)|2018 · ISCED 2|教师工作满意度|直接下载|明确免费|
|[SSES](#ds-sses)|2023 · Round 2|坚持性|申请审核|费用待核|
|[HBSC](#ds-hbsc)|2021/22 · Browser|课业压力|公开汇总表|未见收费说明|
|[GSHS](#ds-gshs)|2015 · IDN v01 · Java|欺凌方式|平台获取|费用待核|
|[CGSS](#ds-cgss)|2015 · CSSD v2.0|最高就读层次|注册或认证|非商业用途免费|

<a id="cat-panel"></a>

## 纵向追踪 · 6

|项目|选定版本|测量示例|获取方式|费用|
|---|---|---|---|---|
|[CFPS](#ds-cfps)|2022|受教育年限|申请审核|费用待核|
|[CEPS](#ds-ceps)|2013/14 · CSSD v1.0 · G9|教育愿望|注册或认证|非商业用途免费|
|[CHARLS](#ds-charls)|2011 · Baseline|最高学历|申请审核|费用待核|
|[CLHLS](#ds-clhls)|1998–2018 · V2 · 2008/09|老年群体受教育年数|申请审核|历史免费说明|
|[MCS](#ds-mcs)|2015–16 · Sweep 6 · SN 8156|对学校功课的满意感|注册或认证|非商业用途免费|
|[NLSY97](#ds-nlsy97)|1997–2021 · R1–20|已完成最高年级|平台获取|明确免费|

<a id="cat-admin"></a>

## 行政与机构记录 · 3

|项目|选定版本|测量示例|获取方式|费用|
|---|---|---|---|---|
|[IPEDS](#ds-ipeds)|Fall 2023 · Final|修读方式与学习层次|直接下载|未见收费说明|
|[CCD](#ds-ccd)|2022/23 · v1a|学校在校人数|直接下载|未见收费说明|
|[DfE-SPC](#ds-dfe-spc)|2023/24|免费校餐资格|直接下载|未见收费说明|

<a id="cat-trial"></a>

## 干预试验 · 3

|项目|选定版本|测量示例|获取方式|费用|
|---|---|---|---|---|
|[STARS](#ds-stars)|2019 · Endline v01|数学分项得分|平台获取|费用待核|
|[EGRS-II](#ds-egrs-ii)|2019 · Wave 4 · v01|英语朗读流利度|申请审核|费用待核|
|[SIHR](#ds-sihr)|2012 · Round 4 · v02|已完成最高年级|平台获取|费用待核|

<a id="cat-log"></a>

## 学习日志 · 4

|项目|选定版本|测量示例|获取方式|费用|
|---|---|---|---|---|
|[OULAD](#ds-oulad)|UCI 349 · 2015|每日资源互动次数|直接下载|明确免费|
|[EdNet](#ds-ednet)|KT1|作答时长|直接下载|未见收费说明|
|[ASSISTments](#ds-assistments)|2009/10 · Skill Builder|首次作答正确性|平台获取|未见收费说明|
|[EPM](#ds-epm)|UCI 346 · 2015|任务序列|直接下载|未见收费说明|

<a id="cat-indicator"></a>

## 统计指标 · 3

|项目|选定版本|测量示例|获取方式|费用|
|---|---|---|---|---|
|[WDI](#ds-wdi)|SE.SEC.ENRR · 1970–2025|中等教育毛入学率|直接下载|明确免费|
|[UIS](#ds-uis)|SDG 4.1.2 · 2026-11 bulk|学段完成率|直接下载|明确免费|
|[HDRO](#ds-hdro)|HDR 2025 · 1990–2023|平均受教育年数|直接下载|未见收费说明|

## 项目详录

<a id="ds-pisa"></a>

### PISA · 国际学生评估项目

**学生感到自己属于所在学校吗？**

2022 · 参测教育系统 · 15 岁在校学生 · 重复横断面<br>
记录单位 · 学生

**测量**　`BELONG` · 派生指数 · 数据说明<br>
第二卷 ST034 学生题组

本例的六个题项和 BELONG 派生指数对应 PISA 2022。PISA 2025 已提供 SAS 和 SPSS 格式的公开数据。跨轮次分析前应核对 2025 代码本、题目措辞和量表可比性。2025 技术报告目前为初稿。

**数据获取**　直接下载 · 明确免费<br>
OECD 第 3 节要求署名并传递署名要求。另查数据集例外与第三方权利。

[数据入口](https://www.oecd.org/en/data/datasets/pisa-2022-database.html) · [测量依据](https://www.oecd.org/en/publications/pisa-2022-results-volume-ii_a97db61c-en/full-report/component-15.html) · [背景资料](https://www.oecd.org/en/publications/pisa-2022-results-volume-iv_5a849c2a-en/full-report/component-7.html) · [使用条款](https://www.oecd.org/en/about/terms-conditions.html) · [费用依据](https://www.oecd.org/en/about/news/press-releases/2024/07/oecd-data-publications-and-analysis-become-freely-accessible.html) · [PISA 2025 数据库与代码本](https://www.oecd.org/en/data/datasets/pisa-2025-database.html)

**数据引用线索**<br>
OECD. Programme for International Student Assessment (2022). https://www.oecd.org/en/data/datasets/pisa-2022-database.html

**代表文献 · 含所选轮次或子集**<br>
[Cross-Economy Stability of Predictor Rankings for Adolescent School Belonging and Mathematics Anxiety: An Explainable Machine-Learning Analysis of PISA 2022](https://doi.org/10.3389/fpsyg.2026.1875261)<br>
*Frontiers in Psychology* (2026) · DOI `10.3389/fpsyg.2026.1875261` · [出版记录](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1875261/abstract)

使用 2022 轮次分析归属感与数学焦虑。

文档核查 2026-12-20　 ·　 [标准化测评](#cat-assessment) · [返回目录](#directory)

---

<a id="ds-timss"></a>

### TIMSS · 国际数学与科学趋势研究

**四年级学生达到哪些数学水平基准？**

2023 · G4 · Ed. 1 · 参测教育系统 · 四年级学生 · 重复横断面<br>
记录单位 · 学生

**测量**　`ASMIBM01–05` · 变量组 · 技术指南<br>
用户指南检索 ASMIBM01

五个分类对应五个合理值。整组使用并纳入抽样权重。

**数据获取**　直接下载 · 明确免费<br>
适用 IEA 存档协议。复制试题或再分发文件前核查具体权限。

[数据入口](https://www.iea.nl/data-tools/repository/timss) · [测量依据](https://www.iea.nl/sites/default/files/2025-02/T23_UG-International-Database.pdf) · [背景资料 / 补充材料](https://www.iea.nl/node/4611) · [使用条款](https://www.iea.nl/sites/default/files/data-repository/Disclaimer_and_License_Agreement.pdf) · [费用依据](https://ilsa-gateway.org/studies/data/1698)

**数据引用线索**<br>
IEA / Boston College. Trends in International Mathematics and Science Study (2023 · G4 · Ed. 1). https://doi.org/10.58150/IEA_TIMSS_2023_G4_data_edition_1

**代表文献 · 其他样本或版本**<br>
[The relations between motivation and mathematics achievement: a cross-cultural study of Asia-Pacific jurisdictions using TIMSS 2023 data](https://doi.org/10.1007/s11858-026-01773-9)<br>
*ZDM – Mathematics Education* (2026) · DOI `10.1007/s11858-026-01773-9` · [出版记录](https://link.springer.com/article/10.1007/s11858-026-01773-9)

论文为五地八年级分析，本条目选取同轮四年级。

文档核查 2026-12-20　 ·　 [标准化测评](#cat-assessment) · [返回目录](#directory)

---

<a id="ds-pirls"></a>

### PIRLS · 国际阅读素养进展研究

**不同教育系统的阅读表现有何差异？**

2021 · Ed. 2 · 参测教育系统 · 四年级目标群体 · 重复横断面<br>
记录单位 · 学生

**测量**　`ASRREA01–05` · 变量组 · 技术指南<br>
IDB Analyzer 手册的整体阅读合理值组

使用全部五个合理值。比较前核实各地测试时间及实际施测年级。

**数据获取**　直接下载 · 明确免费<br>
适用 IEA 存档协议。复制试题或再分发文件前核查具体权限。

[数据入口](https://www.iea.nl/data-tools/repository/pirls) · [测量依据](https://www.iea.nl/sites/default/files/2025-01/Manual-for-the-IDB-Analyzer-%28Version%205%200%29.pdf) · [背景资料](https://www.ilsa-gateway.org/studies/measures/1697) · [使用条款](https://www.iea.nl/sites/default/files/data-repository/Disclaimer_and_License_Agreement.pdf) · [费用依据](https://www.ilsa-gateway.org/studies/data/1697) · [补充材料](https://www.iea.nl/data-tools/repository-direct/1970?cycle=1036)

**数据引用线索**<br>
IEA / Boston College. Progress in International Reading Literacy Study (2021 · Ed. 2). https://doi.org/10.58150/PIRLS_2021_edition_2_including_Log-file_data

**代表文献 · 含所选轮次或子集**<br>
[The interplay between students’ home literacy environment, reading attitudes and comprehension: a serial mediation analysis using PIRLS 2021-data](https://doi.org/10.1186/s40536-024-00233-8)<br>
*Large-scale Assessments in Education* (2024) · DOI `10.1186/s40536-024-00233-8` · [出版记录](https://link.springer.com/article/10.1186/s40536-024-00233-8)

使用 2021 年弗拉芒地区样本。

文档核查 2026-12-20　 ·　 [标准化测评](#cat-assessment) · [返回目录](#directory)

---

<a id="ds-iccs"></a>

### ICCS · 国际公民与公民素养教育研究

**公民知识水平在学校之间有何差异？**

2022 · Ed. 2 · 参测教育系统 · 通常为八年级，另有年龄规则 · 重复横断面<br>
记录单位 · 学生

**测量**　`PV1CIV–PV5CIV` · 变量组 · 技术指南<br>
国际数据库指南检索 PV1CIV

考虑学校聚类并合并全部合理值。部分字段需另行申请。

**数据获取**　直接下载 · 未见收费说明<br>
适用 IEA 存档协议。复制试题或再分发文件前核查具体权限。

[数据入口 / 费用依据](https://www.iea.nl/data-tools/repository/iccs) · [测量依据](https://www.iea.nl/sites/default/files/2024-02/ICCS2022_UG_Chapters_Final.pdf) · [背景资料](https://www.ilsa-gateway.org/studies/designs/1759) · [使用条款](https://www.iea.nl/sites/default/files/data-repository/Disclaimer_and_License_Agreement.pdf) · [补充材料](https://ilsa-gateway.org/studies/data/1759)

**数据引用线索**<br>
IEA. International Civic and Citizenship Education Study (2022 · Ed. 2). https://doi.org/10.58150/ICCS_2022_data_edition_2_including_process_data

**代表文献 · 含所选轮次或子集**<br>
[Tolerancia política y conocimiento cívico en estudiantes colombianos: un análisis a partir de los resultados del estudio internacional de educación cívica y formación ciudadana 2022](https://doi.org/10.21676/23897856.6850)<br>
*Praxis* (2025) · DOI `10.21676/23897856.6850` · [出版记录](https://revistas.unimagdalena.edu.co/index.php/praxis/en/article/view/6850)

哥伦比亚 2022 年公民知识与政治宽容研究。

文档核查 2026-12-20　 ·　 [标准化测评](#cat-assessment) · [返回目录](#directory)

---

<a id="ds-icils"></a>

### ICILS · 国际计算机与信息素养研究

**学校间的数字信息素养有何差异？**

2023 · Ed. 2 · 参测教育系统 · 通常接受八年学校教育，部分地区例外 · 重复横断面<br>
记录单位 · 学生

**测量**　`PV1CIL–PV5CIL` · 变量组 · 技术指南<br>
用户指南的成绩变量章节

使用全部五个合理值。计算思维另有量表和参与规则。

**数据获取**　直接下载 · 未见收费说明<br>
适用 IEA 存档协议。复制试题或再分发文件前核查具体权限。

[数据入口 / 费用依据](https://www.iea.nl/data-tools/repository/icils) · [测量依据](https://www.iea.nl/sites/default/files/2025-02/ICILS_2023_User_Guide.pdf) · [背景资料](https://www.ilsa-gateway.org/studies/designs/1661) · [使用条款](https://www.iea.nl/sites/default/files/data-repository/Disclaimer_and_License_Agreement.pdf) · [补充材料](https://ilsa-gateway.org/studies/data/1661)

**数据引用线索**<br>
IEA. International Computer and Information Literacy Study (2023 · Ed. 2). https://doi.org/10.58150/ICILS_2023_data_2

**代表文献 · 含所选轮次或子集**<br>
[ICILS 2023: Predictors Associated with Digital Competence Performance of Spanish Students in Secondary Education](https://doi.org/10.1007/s10758-025-09935-6)<br>
*Technology, Knowledge and Learning* (2026) · DOI `10.1007/s10758-025-09935-6` · [出版记录](https://uam.scimarina.org/en/ipublic/item/10674415)

使用西班牙 2023 年数据。

文档核查 2026-12-20　 ·　 [标准化测评](#cat-assessment) · [返回目录](#directory)

---

<a id="ds-piaac"></a>

### PIAAC · 成人技能调查

**不同年龄组的读写素养有何差异？**

2023 · Cycle 2 · 参测教育系统 · 16 至 65 岁非机构居住人口 · 重复横断面<br>
记录单位 · 个人

**测量**　`PVLIT1–PVLIT10` · 变量组 · 技术指南<br>
分析手册检索 PVLIT1

合并十个合理值并使用设计权重。年龄差异可能包含出生队列差异。

**数据获取**　直接下载 · 明确免费<br>
OECD 第 3 节要求署名并传递署名要求。另查数据集例外与第三方权利。

[数据入口](https://www.oecd.org/en/data/datasets/piaac-2nd-cycle-database.html) · [测量依据](https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/03/survey-of-adult-skills-2023-data-analysis-manual_07d531f6/25a87a9d-en.pdf) · [背景资料 / 补充材料](https://www.oecd.org/en/about/programmes/piaac/piaac-frequently-asked-questions-faqs.html) · [使用条款](https://www.oecd.org/en/about/terms-conditions.html) · [费用依据](https://www.oecd.org/en/about/news/press-releases/2024/07/oecd-data-publications-and-analysis-become-freely-accessible.html)

**数据引用线索**<br>
OECD. Survey of Adult Skills (2023 · Cycle 2). https://www.oecd.org/en/data/datasets/piaac-2nd-cycle-database.html

**代表文献 · 含所选轮次或子集**<br>
[Literacy scores in majority and minority languages across nine countries: an exploratory and predictive study](https://doi.org/10.1186/s40536-026-00334-6)<br>
*Large-scale Assessments in Education* (2026) · DOI `10.1186/s40536-026-00334-6` · [出版记录](https://link.springer.com/article/10.1186/s40536-026-00334-6)

比较两轮不同语言群体读写表现，含 2022–23 周期。

文档核查 2026-12-20　 ·　 [标准化测评](#cat-assessment) · [返回目录](#directory)

---

<a id="ds-talis"></a>

### TALIS · 教师教学国际调查

**教师对工作的满意度如何？**

2018 · ISCED 2 · 参测教育系统 · 初中阶段教师 · 重复横断面<br>
记录单位 · 教师

**测量**　`T3JOBSA` · 派生指数 · 技术指南<br>
技术报告检索综合指数 T3JOBSA

区分综合满意度、职业满意度和工作环境满意度。

**数据获取**　直接下载 · 明确免费<br>
OECD 第 3 节要求署名并传递署名要求。另查数据集例外与第三方权利。

[数据入口](https://www.oecd.org/en/data/datasets/talis-2018-database.html) · [测量依据](https://www.oecd.org/content/dam/oecd/en/about/programmes/edu/talis/talis2018supportmaterials/TALIS_2018_Technical_Report.pdf) · [背景资料 / 补充材料](https://www.oecd.org/content/dam/oecd/en/about/programmes/edu/talis/talis2018supportmaterials/TALIS_2018-TALIS_Starting_Strong_2018_User_Guide.pdf) · [使用条款](https://www.oecd.org/en/about/terms-conditions.html) · [费用依据](https://www.oecd.org/en/about/news/press-releases/2024/07/oecd-data-publications-and-analysis-become-freely-accessible.html)

**数据引用线索**<br>
OECD. Teaching and Learning International Survey (2018 · ISCED 2). https://www.oecd.org/en/data/datasets/talis-2018-database.html

**代表文献 · 含所选轮次或子集**<br>
[Career Motivation and Job Satisfaction in Türkiye: Mediating Role of Teacher İnnovativeness and İnstructional Practice](https://doi.org/10.1007/s40299-024-00846-1)<br>
*The Asia-Pacific Education Researcher* (2024) · DOI `10.1007/s40299-024-00846-1` · [出版记录](https://link.springer.com/article/10.1007/s40299-024-00846-1)

使用土耳其 2018 年教师样本，具体满意度量表需另核。

文档核查 2026-12-20　 ·　 [专题调查](#cat-survey) · [返回目录](#directory)

---

<a id="ds-sses"></a>

### SSES · 社会与情感能力调查

**不同参测地区的学生坚持性有何差异？**

2023 · Round 2 · 16 个参测地区 · 15 岁学生，部分地区另测 10 岁学生 · 重复横断面<br>
记录单位 · 学生

**测量**　`Persistence` · 测量构念 · 数据说明<br>
任务表现维度，详见学生代码本

仅六地评估 10 岁组。需向 OECD 提交数据申请，测评题目保密。

**数据获取**　申请审核 · 费用待核<br>
研究者提交申请并遵守 SSES 条款，保密题目不得分享。

[数据入口 / 使用条款 / 费用依据](https://www.oecd.org/en/data/datasets/SSES-Round-2-Database.html) · [测量依据](https://www.oecd.org/content/dam/oecd/en/about/programmes/edu/survey-on-social-and-emotional-skills/site-note-r2-2d-report/Site%20note%20China2%202024.pdf) · [背景资料 / 补充材料](https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/05/oecd-survey-on-social-and-emotional-skills-2023-technical-report_06401f20/c37f1703-en.pdf)

**数据引用线索**<br>
OECD. Survey on Social and Emotional Skills (2023 · Round 2). https://www.oecd.org/en/data/datasets/SSES-Round-2-Database.html

**代表文献 · 含所选轮次或子集**<br>
[The Moderating Role of School Relational Climate in the Association Between School Victimization and Adolescents’ Life Satisfaction: A Multilevel Study across 14 Countries](https://doi.org/10.1007/s11482-026-10567-w)<br>
*Applied Research in Quality of Life* (2026) · DOI `10.1007/s11482-026-10567-w` · [出版记录](https://link.springer.com/article/10.1007/s11482-026-10567-w)

使用 2023 年数据研究学校关系与幸福感，不能据此确认坚持性字段。

文档核查 2026-12-20　 ·　 [专题调查](#cat-survey) · [返回目录](#directory)

---

<a id="ds-hbsc"></a>

### HBSC · 学龄儿童健康行为调查

**哪些年龄组报告的课业压力更大？**

2021/22 · Browser · 欧洲、中亚及加拿大 · 11、13 和 15 岁学生 · 重复横断面<br>
记录单位 · 地区 × 年龄 × 性别

**测量**　`Schoolwork pressure` · 公布指标 · 指标或表定义<br>
数据浏览器课业压力页

仅含分组估计值。个体记录另有获取条件。

**数据获取**　公开汇总表 · 未见收费说明<br>
未确认该产品的再分发许可。保留提供方链接，复用前核查条款。

[数据入口 / 测量依据 / 费用依据](https://data-browser.hbsc.org/measure/schoolwork-pressure/) · [背景资料 / 使用条款 / 补充材料](https://www.hbsc.org/data/)

**数据引用线索**<br>
HBSC network / WHO Europe. Health Behaviour in School-aged Children (2021/22 · Browser). https://data-browser.hbsc.org/measure/schoolwork-pressure/

**代表文献 · 含所选轮次或子集**<br>
[The Association Between Schoolwork Pressure and Overweight/Obesity in Swedish Schoolchildren Across Different Socioeconomic Groups](https://doi.org/10.1111/ijpo.70067)<br>
*Pediatric Obesity* (2026) · DOI `10.1111/ijpo.70067` · [出版记录](https://onlinelibrary.wiley.com/doi/10.1111/ijpo.70067)

瑞典多轮调查含 2021/22，论文用到的调查资料超出浏览器汇总表。

文档核查 2026-12-20　 ·　 [专题调查](#cat-survey) · [返回目录](#directory)

---

<a id="ds-gshs"></a>

### GSHS · 全球学校学生健康调查

**过去 30 天学生最常遭遇哪类欺凌？**

2015 · IDN v01 · Java · 印度尼西亚爪哇文件 · 七至十二年级学生 · 横断面<br>
记录单位 · 学生

**测量**　`Q21` · 问卷题号 · 变量字典<br>
爪哇公开文件 Q21 选项

按问题原文及选项编码。不可把爪哇分文件直接外推全国。

**数据获取**　平台获取 · 费用待核<br>
仅限非商业、非营利公共卫生用途。注明来源，发表前向 WHO 提交拟发表成果，并按条款向调查协调员提出共同署名邀请。

[数据入口 / 背景资料 / 使用条款 / 费用依据 / 补充材料](https://extranet.who.int/ncdsmicrodata/index.php/catalog/489/study-description) · [测量依据](https://extranet.who.int/ncdsmicrodata/index.php/catalog/489/variable/F3/V165?name=Q21)

**数据引用线索**<br>
WHO / CDC / Indonesia. Global School-based Student Health Survey (2015 · IDN v01 · Java). https://extranet.who.int/ncdsmicrodata/index.php/catalog/489/study-description

**代表文献 · 含所选轮次或子集**<br>
[Prevalence and correlates of being bullied among adolescents in Indonesia: results from the 2015 Global School-based Student Health Survey](https://doi.org/10.1515/ijamh-2019-0064)<br>
*International Journal of Adolescent Medicine and Health* (2019) · DOI `10.1515/ijamh-2019-0064` · [出版记录](https://pubmed.ncbi.nlm.nih.gov/31393832/)

使用印尼 2015 年调查，论文为全国样本，条目为爪哇分文件。

文档核查 2026-12-20　 ·　 [专题调查](#cat-survey) · [返回目录](#directory)

---

<a id="ds-cgss"></a>

### CGSS · 中国综合社会调查

**不同出生队列曾就读的最高教育层次有何差异？**

2015 · CSSD v2.0 · 中国 · 成年受访者 · 重复横断面<br>
记录单位 · 个人

**测量**　`A7a` · 问卷题号 · 原始问卷<br>
EASS 代码本所附 CGSS 2015 居民问卷 A7a、A7b

A7a 包括在读层次。01、02 跳过 A7b，14 为其他。判断是否毕业须结合 A7b，并核对发布文件的值标签。

**数据获取**　注册或认证 · 非商业用途免费<br>
实名注册，限许可列明的非商业用途。在线提供的子数据集免收费。不得转交、公开实质数据或批量自动采集，不得用于 AI 训练、验证或测试。另核跨境许可、引用、成果提交及销毁义务。

[编码详解与使用条件](docs/china.md)

[数据入口](https://cssd.ruc.edu.cn/dataset/70?versionNo=2.0) · [测量依据](https://jgss.daishodai.ac.jp/research/codebook/EASS2015WorkLifeModuleCodebook.pdf#page=267) · [背景资料](https://cgss.ruc.edu.cn/info/1014/1015.htm) · [使用条款](https://cssd.ruc.edu.cn/api/v1/hub/licenses/3/preview) · [费用依据](https://cssd.ruc.edu.cn/terms_use) · [补充材料](https://cssd.ruc.edu.cn/guide)

**数据引用线索**<br>
Renmin University of China. Chinese General Social Survey (2015 · CSSD v2.0). https://cssd.ruc.edu.cn/dataset/70?versionNo=2.0

**代表文献 · 含所选轮次或子集**<br>
[Tracing the dynamics of intergenerational educational mobility in China](https://doi.org/10.1186/s40711-025-00243-1)<br>
*The Journal of Chinese Sociology* (2025) · DOI `10.1186/s40711-025-00243-1` · [出版记录](https://link.springer.com/article/10.1186/s40711-025-00243-1)

跨七轮 CGSS，包含 2015 年，跨期教育变量需要统一口径。

文档核查 2026-12-20　 ·　 [专题调查](#cat-survey) · [返回目录](#directory)

---

<a id="ds-cfps"></a>

### CFPS · 中国家庭追踪调查

**受访者已完成多少年教育？**

2022 · 中国 · 个人受访者 · 纵向追踪<br>
记录单位 · 个人

**测量**　`CFPS2022EDUY` · 数据字段 · 技术指南<br>
个人库，2022 年技术报告第 3.2.4 节，已完成年限综合变量。

最高学历与就读或离校阶段不一致时，取两种估算中的较高值。后缀 _IM 表示采用热卡插补。计算均值前核查特殊值。

**数据获取**　申请审核 · 费用待核<br>
经 CFPS 数据中心或北大开放研究数据平台申请。项目组 2022 年说明称公开数据可免费申请，现行收费待核。协议索引限个人非营利学术或政策研究，要求保护隐私、注明来源并反馈发表信息。不得转交或公开数据，不得将原始或衍生数据集传至外部人工智能服务。

> **使用条款**　仅取得该页面的索引文本。使用前请向提供方核实当前协议。

[编码详解与使用条件](docs/china.md)

[数据入口](https://www.isss.pku.edu.cn/cfps/en/data/public/index.htm) · [测量依据](https://www.isss.pku.edu.cn/cfps/docs/20241102182535367192.pdf) · [背景资料](https://www.isss.pku.edu.cn/cfps/docs/20191120153635719411.pdf) · [使用条款](https://www.isss.pku.edu.cn/cfps/sjzx/yhsyxy/7e0dd1025b004c0c8fb0188e19ae0e4f.htm) · [费用依据](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2026.1867171/full) · [补充材料](https://www.isss.pku.edu.cn/cfps/cjwt/fbxg/1379028.htm)

**数据引用线索**<br>
Peking University. China Family Panel Studies (2022). https://www.isss.pku.edu.cn/cfps/en/data/public/index.htm

**代表文献 · 含所选轮次或子集**<br>
[The Association Between Parental Homework Checking and Chinese Adolescents’ Loneliness: The Mediating Role of Academic Pressure and the Moderating Role of Parental Educational Expectations](https://doi.org/10.3390/bs16060860)<br>
*Behavioral Sciences* (2026) · DOI `10.3390/bs16060860` · [出版记录](https://www.mdpi.com/2076-328X/16/6/860)

第 3.2.5 节以 cfps2022eduy 为控制变量。研究仅对 2022 年单轮数据作横截面分析。

文档核查 2026-12-20　 ·　 [纵向追踪](#cat-panel) · [返回目录](#directory)

---

<a id="ds-ceps"></a>

### CEPS · 中国教育追踪调查

**九年级学生希望读到哪个教育阶段？**

2013/14 · CSSD v1.0 · G9 · 中国 · 基线九年级学生 · 纵向追踪<br>
记录单位 · 学生

**测量**　`C22` · 问卷题号 · 原始问卷<br>
九年级学生问卷 C 部分第 22 题

该题问希望达到的学历，不能直接解释为预期可实现的学历。题号不保证等于数据列名，下一轮八年级问卷相似问题为 B18。

**数据获取**　注册或认证 · 非商业用途免费<br>
实名注册，限许可列明的非商业用途。在线提供的子数据集免收费。不得转交、公开实质数据或批量自动采集，不得用于 AI 训练、验证或测试。另核跨境许可、引用、成果提交及销毁义务。

[数据入口](https://cssd.ruc.edu.cn/dataset/144?versionNo=1.0) · [测量依据](https://ceps.ruc.edu.cn/__local/E/3E/53/A79731C8960FF6CBE305DFCD9E4_AFFB258D_774B3.pdf?e=.pdf) · [背景资料](https://ceps.ruc.edu.cn/__local/B/D8/E0/9AF3AF02994CCA5B32D90019E6F_C13CF117_18387C.pdf?e=.pdf) · [使用条款](https://cssd.ruc.edu.cn/api/v1/hub/licenses/3/preview) · [费用依据](https://cssd.ruc.edu.cn/terms_use) · [补充材料](https://cssd.ruc.edu.cn/guide)

**数据引用线索**<br>
Renmin University of China. China Education Panel Survey (2013/14 · CSSD v1.0 · G9). https://cssd.ruc.edu.cn/dataset/144?versionNo=1.0

**代表文献 · 含所选轮次或子集**<br>
[Internal Migration: Understanding Parent-Child Differences in Educational Expectations](https://doi.org/10.1007/s11113-024-09863-w)<br>
*Population Research and Policy Review* (2024) · DOI `10.1007/s11113-024-09863-w` · [出版记录](https://pubmed.ncbi.nlm.nih.gov/40123763/)

使用基线亲子教育期望资料，需区分年级问卷。

文档核查 2026-12-20　 ·　 [纵向追踪](#cat-panel) · [返回目录](#directory)

---

<a id="ds-charls"></a>

### CHARLS · 中国健康与养老追踪调查

**中老年人的学历分布有何差异？**

2011 · Baseline · 中国 · 45 岁及以上目标人群和配偶 · 纵向追踪<br>
记录单位 · 个人

**测量**　`BD001` · 问卷题号 · 原始问卷<br>
家户问卷，基本信息 BD001

BD001 对应本人，BF004 对应配偶。注册后按轮次申请。

**数据获取**　申请审核 · 费用待核<br>
签署用户协议，核实身份并按轮申请。未确认再分发授权。

[数据入口](https://charls.pku.edu.cn/sj/a2011nqgjxdc.htm) · [测量依据](https://charls.pku.edu.cn/wenjian/jixianjiahuwenjuan.pdf) · [背景资料 / 补充材料](https://charls.pku.edu.cn/) · [使用条款 / 费用依据](https://charls.pku.edu.cn/Faq/cjwt.htm)

**数据引用线索**<br>
Peking University. China Health and Retirement Longitudinal Study (2011 · Baseline). https://charls.pku.edu.cn/sj/a2011nqgjxdc.htm

**代表文献 · 设计或方法**<br>
[Cohort profile: the China Health and Retirement Longitudinal Study (CHARLS)](https://doi.org/10.1093/ije/dys203)<br>
*International Journal of Epidemiology* (2014) · DOI `10.1093/ije/dys203` · [出版记录](https://pubmed.ncbi.nlm.nih.gov/23243115/)

队列方法论文介绍 2011–12 年基线。

文档核查 2026-12-20　 ·　 [纵向追踪](#cat-panel) · [返回目录](#directory)

---

<a id="ds-clhls"></a>

### CLHLS · 中国老年健康影响因素跟踪调查

**受教育年数与晚年功能状况有何关联？**

1998–2018 · V2 · 2008/09 · 中国 · 65 岁及以上老年受访者 · 纵向追踪<br>
记录单位 · 个人

**测量**　`Years of schooling` · 测量构念 · 二手文献<br>
论文方法部分 Education 小节，2008 年分析基线。纵向文件原始列名待核。

论文将年数分为 0、1–6、7 年及以上。分组由研究者构建。所链接的 2008 年代码本属于另行发布的横截面文件。

**数据获取**　申请审核 · 历史免费说明<br>
WBO7LK 纵向包 V2 索引提示，受限文件需登录并申请加入 CLHLS 用户组。页面的 CC0 字段不足以证明受限记录可再分发。请核对所选文件的协议和收费，不能套用历史免费说明或 2008 年横截面条款。

> **使用条款**　仅取得该页面的索引文本。使用前请向提供方核实当前协议。

[编码详解与使用条件](docs/china.md)

[数据入口](https://opendata.pku.edu.cn/file.xhtml?fileId=10357) · [测量依据](https://link.springer.com/article/10.1186/s12877-018-0785-4) · [背景资料](https://opendata.pku.edu.cn/dataset.xhtml?persistentId=doi%3A10.18170%2FDVN%2FZ6TVA0) · [使用条款](https://opendata.pku.edu.cn/dataset.xhtml?persistentId=doi%3A10.18170%2FDVN%2FWBO7LK&version=2.0) · [费用依据](https://pmc.ncbi.nlm.nih.gov/articles/PMC3893304/) · [补充材料](https://opendata.pku.edu.cn/file.xhtml?fileId=292&version=1.1)

**数据引用线索**<br>
Peking University. Chinese Longitudinal Healthy Longevity Survey (1998–2018 · V2 · 2008/09). DOI 10.18170/DVN/WBO7LK. https://opendata.pku.edu.cn/file.xhtml?fileId=10357

**代表文献 · 含所选轮次或子集**<br>
[The relationship and mechanism between education and functional health status transition among older persons in China](https://doi.org/10.1186/s12877-018-0785-4)<br>
*BMC Geriatrics* (2018) · DOI `10.1186/s12877-018-0785-4` · [出版记录](https://pmc.ncbi.nlm.nih.gov/articles/PMC5896027/)

老年教育与功能状况分析，包含 2008 年调查。

文档核查 2026-12-20　 ·　 [纵向追踪](#cat-panel) · [返回目录](#directory)

---

<a id="ds-mcs"></a>

### MCS · 英国千禧世代队列研究

**青少年对自己的学校功课感到多满意？**

2015–16 · Sweep 6 · SN 8156 · 英国 · 约 14 岁的队列成员 · 纵向追踪<br>
记录单位 · 个人

**测量**　`SCWK` · 问卷题号 · 原始问卷<br>
青少年问卷 SCWK

1 表示最满意，7 表示最不满意。SCHL 另指学校本身。

**数据获取**　注册或认证 · 非商业用途免费<br>
注册并核查主文件 UKDS 最终用户许可。链接数据可能另需审批。

[数据入口](https://cls.ucl.ac.uk/cls-studies/millennium-cohort-study/mcs-age-14-sweep/) · [测量依据](https://cls.ucl.ac.uk/wp-content/uploads/2017/12/MCS6-Young-Person-Questionnaire.pdf) · [背景资料 / 补充材料](https://doc.ukdataservice.ac.uk/doc/8156/mrdoc/pdf/mcs6_user_guide_ed2_2020-08-10.pdf) · [使用条款](https://ukdataservice.ac.uk/find-data/access-conditions/safeguarded-access/) · [费用依据](https://ukdataservice.ac.uk/help/access-policy/frequently-asked-questions-faqs-about-how-to-get-data-and-our-access-policy/)

**数据引用线索**<br>
UCL Centre for Longitudinal Studies. Millennium Cohort Study (2015–16 · Sweep 6 · SN 8156). https://cls.ucl.ac.uk/cls-studies/millennium-cohort-study/mcs-age-14-sweep/

**代表文献 · 含所选轮次或子集**<br>
[Social Media Use and Adolescent Mental Health: Findings From the UK Millennium Cohort Study](https://doi.org/10.1016/j.eclinm.2018.12.005)<br>
*EClinicalMedicine* (2018) · DOI `10.1016/j.eclinm.2018.12.005` · [出版记录](https://pmc.ncbi.nlm.nih.gov/articles/PMC6537508/)

使用 14 岁轮次讨论社交媒体与心理健康，SCWK 为另选题项。

文档核查 2026-12-20　 ·　 [纵向追踪](#cat-panel) · [返回目录](#directory)

---

<a id="ds-nlsy97"></a>

### NLSY97 · 美国青年纵向调查 1997 队列

**截至最近一次受访，受访者完成的最高年级是什么？**

1997–2021 · R1–20 · 美国 · 1980 至 1984 年出生者 · 纵向追踪<br>
记录单位 · 个人

**测量**　`CVC_HGC_EVER` · 数据字段 · 技术指南<br>
教育变量构建附录一

个人末次访谈时间不同。使用 NLS Investigator 时确认数据截止轮次。

**数据获取**　平台获取 · 明确免费<br>
NLS Investigator 免费提供公开文件，浏览无需账户，在线保存数据集则需账户。限制文件另查，未确认再分发权限。

[数据入口 / 使用条款 / 费用依据](https://www.nlsinfo.org/content/getting-started/accessing-data) · [测量依据](https://www.nlsinfo.org/content/cohorts/nlsy97/other-documentation/codebook-supplement/appendix-1-education-variable) · [背景资料](https://www.bls.gov/nls/notices/2024/nlsy97-data-release-20.htm) · [补充材料](https://www.bls.gov/nls/cohorts.htm)

**数据引用线索**<br>
US Bureau of Labor Statistics. National Longitudinal Survey of Youth 1997 (1997–2021 · R1–20). https://www.nlsinfo.org/content/getting-started/accessing-data

**代表文献 · 其他样本或版本**<br>
[Understanding links between adolescent health and educational attainment](https://doi.org/10.1353/dem.0.0078)<br>
*Demography* (2009) · DOI `10.1353/dem.0.0078` · [出版记录](https://pmc.ncbi.nlm.nih.gov/articles/PMC2831357/)

使用 1997–2003 年资料，未覆盖全部二十轮。

文档核查 2026-12-20　 ·　 [纵向追踪](#cat-panel) · [返回目录](#directory)

---

<a id="ds-ipeds"></a>

### IPEDS · 美国高等教育综合数据系统

**不同学习层次和修读方式的在校人数有何差异？**

Fall 2023 · Final · 美国 · 报送数据的高等教育机构 · 重复横断面<br>
记录单位 · 院校 × 注册学生组

**测量**　`EFALEVEL` · 数据字段 · 指标或表定义<br>
秋季在校生表，记录键 UNITID × EFALEVEL

EFALEVEL 标识分组，需要配合人数列使用。避免合计行和分组行重复计数。

**数据获取**　直接下载 · 未见收费说明<br>
联邦目录将本产品标为公开，许可栏列 CC0 1.0。勿据此推断整包其他文件均适用该许可。

[数据入口 / 测量依据 / 使用条款 / 费用依据](https://catalog.data.gov/dataset/ipeds-fall-enrollment-race-ethnicity-gender-attendance-status-and-level-of-student-fa-2023) · [背景资料 / 补充材料](https://nces.ed.gov/ipeds)

**数据引用线索**<br>
NCES. Integrated Postsecondary Education Data System (Fall 2023 · Final). https://catalog.data.gov/dataset/ipeds-fall-enrollment-race-ethnicity-gender-attendance-status-and-level-of-student-fa-2023

**代表文献 · 其他样本或版本**<br>
[Measuring Geographic Opportunity for Higher Education in US Metropolitan Areas](https://doi.org/10.1057/s41307-024-00381-0)<br>
*Higher Education Policy* (2024) · DOI `10.1057/s41307-024-00381-0` · [出版记录](https://link.springer.com/article/10.1057/s41307-024-00381-0)

论文使用 2018/19 年资料，条目为 2023 年秋季表。

文档核查 2026-12-20　 ·　 [行政与机构记录](#cat-admin) · [返回目录](#directory)

---

<a id="ds-ccd"></a>

### CCD · 美国基础教育公共核心数据

**公立学校的在校生规模如何？**

2022/23 · v1a · 美国 · 公立中小学 · 重复横断面<br>
记录单位 · 学校 × 学籍分组

**测量**　`Student membership` · 公布指标 · 指标或表定义<br>
IES 第 1a 版按年级、族群及性别分列的在籍人数

在籍数据须匹配同年名录。区分受保护的单元格与零。

**数据获取**　直接下载 · 未见收费说明<br>
IES 标明该版本公开使用、无权重。未核实文件再分发许可。

[数据入口 / 测量依据 / 使用条款 / 费用依据](https://ies.ed.gov/use-work/dataset/2022-23-common-core-data-ccd-universe-files-version-1a?pubid=2024151) · [背景资料](https://nces.ed.gov/ccd/quickfacts.asp) · [补充材料](https://nces.ed.gov/ccd/files.asp)

**数据引用线索**<br>
NCES. Common Core of Data (2022/23 · v1a). https://ies.ed.gov/use-work/dataset/2022-23-common-core-data-ccd-universe-files-version-1a?pubid=2024151

**代表文献 · 其他样本或版本**<br>
[School desegregation by redrawing district boundaries](https://doi.org/10.1038/s41598-024-71578-x)<br>
*Scientific Reports* (2024) · DOI `10.1038/s41598-024-71578-x` · [出版记录](https://www.nature.com/articles/s41598-024-71578-x)

论文使用 2021/22 学年，早于本条目一年。

文档核查 2026-12-20　 ·　 [行政与机构记录](#cat-admin) · [返回目录](#directory)

---

<a id="ds-dfe-spc"></a>

### DfE-SPC · 英格兰学校、学生及其特征统计

**各地区免费校餐资格比例有何差异？**

2023/24 · 英格兰 · 学校普查覆盖学生 · 重复横断面<br>
记录单位 · 地区 × 年份

**测量**　`FSM eligibility by region` · 公布指标 · 指标或表定义<br>
地区免费校餐资格表，筛选 2023/24

资格和实际领取不同。该表为英格兰地区汇总数据。

**数据获取**　直接下载 · 未见收费说明<br>
开放政府许可。注明来源并核实例外范围。

[数据入口 / 测量依据 / 使用条款 / 费用依据](https://explore-education-statistics.service.gov.uk/find-statistics/school-pupils-and-their-characteristics/2023-24/explore) · [背景资料](https://explore-education-statistics.service.gov.uk/find-statistics/school-pupils-and-their-characteristics/2023-24) · [补充材料](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/)

**数据引用线索**<br>
Department for Education. Schools, pupils and their characteristics (2023/24). https://explore-education-statistics.service.gov.uk/find-statistics/school-pupils-and-their-characteristics/2023-24/explore

**代表文献 · 关联数据产品**<br>
[Data Resource: the National Pupil Database (NPD)](https://ijpds.org/index.php/ijpds/article/view/1101)<br>
*International Journal of Population Data Science* (2019) · DOI `10.23889/ijpds.v4i1.1101`

介绍国家学生数据库中的学校普查，条目为另一种地区汇总产品。

文档核查 2026-12-20　 ·　 [行政与机构记录](#cat-admin) · [返回目录](#directory)

---

<a id="ds-stars"></a>

### STARS · 加纳教师问责与差异化教学试验

**试验各组的数学分项成绩有何差异？**

2019 · Endline v01 · 加纳 · 样本小学学生 · 随机试验<br>
记录单位 · 学生

**测量**　`maths_h_score` · 数据字段 · 变量字典<br>
student_data.dta 的 H 部分

该变量为分项分数。估计效果前核查学区组分配及校级对比。

**数据获取**　平台获取 · 费用待核<br>
公开使用版。遵守研究引用要求并查看下载条款。未确认通用复用许可。

[数据入口 / 背景资料 / 使用条款 / 费用依据 / 补充材料](https://microdata.worldbank.org/catalog/5943) · [测量依据](https://microdata.worldbank.org/catalog/5943/variable/F6/V1850?name=maths_h_score)

**数据引用线索**<br>
A. Fitzpatrick, A. Lucas & S. Beg. Strengthening Teachers Accountability to Reach All Students (2019 · Endline v01). DOI 10.48529/nag7-bn13. https://microdata.worldbank.org/catalog/5943

**代表文献 · 设计或方法**<br>
[Facilitating real-time cost collection and evaluating cost-effectiveness in a multi-armed study with government partners in Ghana](https://doi.org/10.1080/19439342.2021.2024589)<br>
*Journal of Development Effectiveness* (2023) · DOI `10.1080/19439342.2021.2024589` · [出版记录](https://poverty-action.org/sites/default/files/2024-07/Facilitating%20real-time%20cost%20collection%20and%20evaluating%20cost-effectiveness%20in%20a%20multi-armed%20study%20with%20government%20partners%20in%20Ghana%20%281%29.pdf)

加纳 STARS 成本研究，未用作 H 部分得分的字段依据。

文档核查 2026-12-20　 ·　 [干预试验](#cat-trial) · [返回目录](#directory)

---

<a id="ds-egrs-ii"></a>

### EGRS-II · 南非小学低年级阅读研究二期

**各干预组的英语朗读流利度有何差异？**

2019 · Wave 4 · v01 · 南非姆普马兰加省 · 180 所试验小学的三年级队列 · 随机试验<br>
记录单位 · 学生

**测量**　`English oral reading fluency` · 测量构念 · 数据说明<br>
测量工具，学生评估部分

核对测评语言、队列与校级分组。需按非商业用途申请许可。

**数据获取**　申请审核 · 费用待核<br>
许可文件仅供非商业用途。依存档条件申请。

[数据入口 / 测量依据 / 使用条款 / 费用依据](https://microdata.worldbank.org/catalog/3863) · [背景资料 / 补充材料](https://microdata.worldbank.org/catalog/3863/related-materials)

**数据引用线索**<br>
Department of Basic Education and University of the Witwatersrand (2020). Early Grade Reading Study 2019, Wave 4. Version 1. DataFirst. DOI 10.25828/h109-3y92. https://microdata.worldbank.org/catalog/3863

**代表文献 · 含所选轮次或子集**<br>
[Can virtual replace in-person coaching? Experimental evidence on teacher professional development and student learning](https://doi.org/10.1016/j.jdeveco.2021.102815)<br>
*Journal of Development Economics* (2022) · DOI `10.1016/j.jdeveco.2021.102815` · [出版记录](https://www.sciencedirect.com/science/article/pii/S0304387821001668)

南非教师指导试验，追踪至 2019 年三年级。

文档核查 2026-12-20　 ·　 [干预试验](#cat-trial) · [返回目录](#directory)

---

<a id="ds-sihr"></a>

### SIHR · 马拉维教育、收入与健康风险试验

**现金转移干预后参与者完成了哪个教育阶段？**

2012 · Round 4 · v02 · 马拉维松巴地区 · 自基线追访的女性核心受访者 · 随机试验<br>
记录单位 · 个人

**测量**　`s7q07a` · 数据字段 · 变量字典<br>
SIHR4_PII_S7A_public.dta 第 7A 节

换算年限前核对类别与配套字段。需连接干预分组并评估失访。

**数据获取**　平台获取 · 费用待核<br>
公开使用版。遵守研究引用要求并查看下载条款。未确认通用复用许可。

[数据入口 / 使用条款 / 费用依据](https://microdata.worldbank.org/index.php/catalog/3778) · [测量依据](https://microdata.worldbank.org/catalog/3778/variable/F18/V634?name=s7q07a) · [背景资料 / 补充材料](https://microdata.worldbank.org/catalog/3778/data-dictionary/F18)

**数据引用线索**<br>
B. Özler, S. Baird, C. McIntosh & E. Chirwa. Schooling, Income, and Health Risk (2012 · Round 4 · v02). DOI 10.48529/pqf5-2594. https://microdata.worldbank.org/index.php/catalog/3778

**代表文献 · 设计或方法**<br>
[When the money runs out: Do cash transfers have sustained effects on human capital accumulation?](https://doi.org/10.1016/j.jdeveco.2019.04.004)<br>
*Journal of Development Economics* (2019) · DOI `10.1016/j.jdeveco.2019.04.004` · [出版记录](https://hsrc.himmelfarb.gwu.edu/sphhs_global_facpubs/355/)

马拉维现金转移试验后续研究，未确认文件修订号一致。

文档核查 2026-12-20　 ·　 [干预试验](#cat-trial) · [返回目录](#directory)

---

<a id="ds-oulad"></a>

### OULAD · 英国开放大学学习分析数据集

**学生每天与某项资源互动多少次？**

UCI 349 · 2015 · 英国 · 七个模块的选课学生 · 行为日志<br>
记录单位 · 学生 × 模块开课批次 × 资源 × 日

**测量**　`sum_click` · 数据字段 · 数据说明<br>
论文 Data Records 的 studentVle.csv

点击次数无法直接衡量注意力或学习时长。连接时保留模块及开课批次。

**数据获取**　直接下载 · 明确免费<br>
CC BY 4.0。署名、链接许可并说明修改。

[数据入口 / 背景资料 / 使用条款 / 补充材料](https://archive.ics.uci.edu/dataset/349/open%2Buniversity%2Blearning%2Banalytics%2Bdataset) · [测量依据 / 费用依据](https://pmc.ncbi.nlm.nih.gov/articles/PMC5704676/)

**数据引用线索**<br>
The Open University / UCI. Open University Learning Analytics Dataset (UCI 349 · 2015). DOI 10.24432/C5KK69. https://archive.ics.uci.edu/dataset/349/open%2Buniversity%2Blearning%2Banalytics%2Bdataset

**代表文献 · 设计或方法**<br>
[Open University Learning Analytics dataset](https://doi.org/10.1038/sdata.2017.171)<br>
*Scientific Data* (2017) · DOI `10.1038/sdata.2017.171` · [出版记录](https://pmc.ncbi.nlm.nih.gov/articles/PMC5704676/)

数据说明论文，含 studentVle 表结构。

文档核查 2026-12-20　 ·　 [学习日志](#cat-log) · [返回目录](#directory)

---

<a id="ds-ednet"></a>

### EdNet · EdNet 智能辅导交互数据集

**不同题目的作答时长有何差异？**

KT1 · 韩国 Santa 平台 · 语言考试备考用户 · 行为日志<br>
记录单位 · 学习者 × 作答事件

**测量**　`elapsed_time` · 数据字段 · 数据说明<br>
KT1 字段说明，毫秒

时间戳经过平移。记录实际下载批次，仅按非商业研究条件使用。

**数据获取**　直接下载 · 未见收费说明<br>
CC BY-NC 4.0。署名并限非商业使用。

[数据入口 / 测量依据 / 背景资料 / 使用条款 / 费用依据 / 补充材料](https://github.com/riiid/ednet)

**数据引用线索**<br>
Riiid. EdNet student interaction dataset (KT1). https://github.com/riiid/ednet

**代表文献 · 设计或方法**<br>
[EdNet: A Large-Scale Hierarchical Dataset in Education](https://link.springer.com/chapter/10.1007/978-3-030-52240-7_13)<br>
*Artificial Intelligence in Education · AIED* (2020) · DOI `10.1007/978-3-030-52240-7_13`

介绍 EdNet 的会议论文，KT1 子集另查原项目。

文档核查 2026-12-20　 ·　 [学习日志](#cat-log) · [返回目录](#directory)

---

<a id="ds-assistments"></a>

### ASSISTments · ASSISTments 技能练习数据集

**学习者首次独立答对的比例如何？**

2009/10 · Skill Builder · ASSISTments 平台 · 参与掌握练习的学生 · 行为日志<br>
记录单位 · 学习者 × 题目记录

**测量**　`correct` · 数据字段 · 数据说明<br>
数据说明的 correct 字段

求助也可记为零。核查重复题目行及所选文件版本。

**数据获取**　平台获取 · 未见收费说明<br>
未确认该产品的再分发许可。保留提供方链接，复用前核查条款。

[数据入口 / 背景资料 / 使用条款 / 费用依据 / 补充材料](https://sites.google.com/site/assistmentsdata/home/2009-2010-assistment-data/skill-builder-data-2009-2010) · [测量依据](https://sites.google.com/site/assistmentsdata/home/2009-2010-assistment-data)

**数据引用线索**<br>
ASSISTments research team. ASSISTments Skill Builder (2009/10 · Skill Builder). https://sites.google.com/site/assistmentsdata/home/2009-2010-assistment-data/skill-builder-data-2009-2010

**代表文献 · 含所选轮次或子集**<br>
[Deep knowledge tracing with learning curves](https://doi.org/10.3389/fpsyg.2023.1150329)<br>
*Frontiers in Psychology* (2023) · DOI `10.3389/fpsyg.2023.1150329` · [出版记录](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2023.1150329/full)

明确使用 2009/10 年技能练习子集及其他数据。

文档核查 2026-12-20　 ·　 [学习日志](#cat-log) · [返回目录](#directory)

---

<a id="ds-epm"></a>

### EPM · 教育过程挖掘学习分析数据集

**学生在实验课中如何切换练习任务？**

UCI 346 · 2015 · 意大利 · 工程专业一年级本科生 · 行为日志<br>
记录单位 · 学生 × 实验场次 × 活动

**测量**　`exercise` · 数据字段 · 数据说明<br>
Processes 文件夹及练习和特征说明

使用已处理的活动数据。按学生和场次分别排序。

**数据获取**　直接下载 · 未见收费说明<br>
CC BY 4.0。署名、链接许可并说明修改。

[数据入口 / 测量依据 / 背景资料 / 使用条款 / 费用依据 / 补充材料](https://archive.ics.uci.edu/dataset/346/educational%2Bprocess%2Bmining%2Bepm%2Ba%2Blearning%2Banalytics%2Bdata%2Bset)

**数据引用线索**<br>
University of Genoa / UCI. Educational Process Mining (UCI 346 · 2015). https://doi.org/10.24432/C5NP5K

**代表文献 · 关联数据产品**<br>
[A learning analytics approach to correlate the academic achievements of students with interaction data from an educational simulator](https://doi.org/10.1007/978-3-319-24258-3_26)<br>
*Design for Teaching and Learning in a Networked World · EC-TEL* (2015) · DOI `10.1007/978-3-319-24258-3_26` · [出版记录](https://research.tue.nl/p/en/research-outputs/a-learning-analytics-approach-to-correlate-the-academic-achieveme)

热那亚模拟器研究会议论文，未确认与 UCI 346 所有文件完全一致。

文档核查 2026-12-20　 ·　 [学习日志](#cat-log) · [返回目录](#directory)

---

<a id="ds-wdi"></a>

### WDI · 世界发展指标

**中等教育毛入学率如何变化？**

SE.SEC.ENRR · 1970–2025 · 全球 · 全部中学在校生与法定中学学龄人口 · 时间序列<br>
记录单位 · 经济体 × 年份

**测量**　`SE.SEC.ENRR` · 公布指标 · 指标或表定义<br>
DataBank 元数据 SE.SEC.ENRR

分子含超龄及低龄学生，数值可高于 100%。各地年份覆盖不同。

**数据获取**　直接下载 · 明确免费<br>
CC BY 4.0。署名、链接许可并说明修改。

[数据入口 / 背景资料 / 使用条款 / 补充材料](https://data.worldbank.org/indicator/SE.SEC.ENRR) · [测量依据](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SE.SEC.ENRR) · [费用依据](https://data.worldbank.org/)

**数据引用线索**<br>
World Bank / UNESCO UIS. World Development Indicators (SE.SEC.ENRR · 1970–2025). https://data.worldbank.org/indicator/SE.SEC.ENRR

**代表文献 · 同一统计系列**<br>
[COVID-19 school closures, learning losses and intergenerational mobility](https://doi.org/10.1057/s41599-026-06967-w)<br>
*Humanities and Social Sciences Communications* (2026) · DOI `10.1057/s41599-026-06967-w` · [出版记录](https://www.nature.com/articles/s41599-026-06967-w)

中学毛入学率图引用 WDI，导出批次可能不同。

文档核查 2026-12-20　 ·　 [统计指标](#cat-indicator) · [返回目录](#directory)

---

<a id="ds-uis"></a>

### UIS · 联合国教科文组织教育统计数据

**不同教育阶段的完成率有何差异？**

SDG 4.1.2 · 2026-11 bulk · 全球 · 超过目标学段末年级规定年龄 3 至 5 岁的人群 · 时间序列<br>
记录单位 · 国家 × 学段 × 年份

**测量**　`SDG 4.1.2` · 公布指标 · 指标或表定义<br>
教育浏览器筛选 4.1.2 及学段

区分模型估计和观测值。动态序列需要记录导出日与发布批次。

**数据获取**　直接下载 · 明确免费<br>
UIS 默认允许免费分享，适用 CC BY-SA 4.0。注明完整来源网址及提取日期，复用前检查例外。

[数据入口](https://databrowser.uis.unesco.org/resources/bulk) · [测量依据](https://www.uis.unesco.org/sites/default/files/medias/fichiers/2025/07/Metadata-4.1.2.pdf) · [背景资料](https://databrowser.uis.unesco.org/about) · [使用条款 / 费用依据](https://databrowser.uis.unesco.org/terms-and-conditions) · [补充材料](https://databrowser.uis.unesco.org/)

**数据引用线索**<br>
UNESCO Institute for Statistics. UNESCO Institute for Statistics Education Data (SDG 4.1.2 · 2026-11 bulk). https://databrowser.uis.unesco.org/resources/bulk

**代表文献 · 设计或方法**<br>
[A Bayesian model for estimating Sustainable Development Goal indicator 4.1.2: School completion rates](https://doi.org/10.1111/rssc.12595)<br>
*Journal of the Royal Statistical Society Series C* (2022) · DOI `10.1111/rssc.12595` · [出版记录](https://tcg.uis.unesco.org/wp-content/uploads/sites/4/2022/11/WG_HHS_3_Completion-rate-model-JRSS-C.pdf)

介绍 4.1.2 的估计方法，早于当前发布版。

文档核查 2026-12-20　 ·　 [统计指标](#cat-indicator) · [返回目录](#directory)

---

<a id="ds-hdro"></a>

### HDRO · 人类发展报告综合指数及组成指标

**不同国家成年人平均受教育年数有何差异？**

HDR 2025 · 1990–2023 · 全球 · 25 岁及以上成年人 · 时间序列<br>
记录单位 · 经济体 × 年份

**测量**　`Mean years of schooling` · 公布指标 · 技术指南<br>
综合指数及组成指标表，HDI 教育维度

区分实际平均受教育年数与预期受教育年数。趋势比较采用同一发布版。

**数据获取**　直接下载 · 未见收费说明<br>
HDR 网站条款注明 CC BY 3.0 IGO。署名并核实底层第三方数据。

[数据入口 / 费用依据](https://hdr.undp.org/data-center/documentation-and-downloads) · [测量依据](https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Technical_Notes.pdf) · [背景资料 / 补充材料](https://hdr.undp.org/sites/default/files/publications/additional-files/2023-06/ahdr-2022-full-report.pdf) · [使用条款](https://hdr.undp.org/terms-use)

**数据引用线索**<br>
UNDP Human Development Report Office. Human Development Report composite indices and components (HDR 2025 · 1990–2023). https://hdr.undp.org/data-center/documentation-and-downloads

**代表文献 · 其他样本或版本**<br>
[The Subnational Human Development Database](https://doi.org/10.1038/sdata.2019.38)<br>
*Scientific Data* (2019) · DOI `10.1038/sdata.2019.38` · [出版记录](https://pubmed.ncbi.nlm.nih.gov/30860498/)

使用早期 HDRO 资料构建次国家数据，早于 2025 年版本。

文档核查 2026-12-20　 ·　 [统计指标](#cat-indicator) · [返回目录](#directory)

---

## 来源与使用

引用数据时请注明提供方、版本及实际使用的文件。讨论示例研究时另引原论文。仓库原创内容采用 [MIT 许可](LICENSE)，适用范围见[第三方资料与品牌说明](NOTICE.md)。

[参与维护](CONTRIBUTING.md) · [版本记录](CHANGELOG.md) · [核查依据与限制](docs/evidence.md) · [返回目录](#directory)
