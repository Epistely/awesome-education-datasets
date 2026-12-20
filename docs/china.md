# Educational attainment in three Chinese surveys

[English directory](../README.md) · [中文目录](../README.zh-CN.md) · 2026-12-20

## 三项调查的测量差异

|Study|What is measured|分析边界|
|---|---|---|
|CFPS 2022|Derived years completed|累计完成年数。插补版需单独标明。|
|CGSS 2015|Highest level attended, including ongoing study|最高就读层次。毕业状态另见 A7b。|
|CLHLS 2008/09|Years attended, grouped in a published analysis|研究者设定的年限分组不能用作原始值标签。|

The measures capture different aspects of education. Before pooling samples, define the target construct and document the treatment of enrolment, completion, missing responses and year-to-level conversions.

合并样本前先确定要比较的是就读层次、完成学历还是上学年数。逐项记录在读、未完成、特殊值及学制换算规则。三个项目都没有在本轮读取受限个体文件。

## CFPS · 2022

[Public data](https://www.isss.pku.edu.cn/cfps/en/data/public/index.htm) · [Technical guide §3.2.4](https://www.isss.pku.edu.cn/cfps/docs/20241102182535367192.pdf) · [User agreement](https://www.isss.pku.edu.cn/cfps/sjzx/yhsyxy/7e0dd1025b004c0c8fb0188e19ae0e4f.htm)

**Construction / 构造规则**

- The individual file distinguishes highest completed level (CFPS2022EDU), stage at exit or current attendance (CFPS2022SCH), years completed (CFPS2022EDUY) and hot-deck imputed years (CFPS2022EDUY_IM). The first two fields encode stages. Use the latter pair for duration.
- 同阶段时，按学历对应年限换算。不同阶段时，取两种估计中的较高值。一种按已完成学历换算，另一种将前一阶段学制年数与未完成阶段的实际已读年数相加。并非直接将学历档位相加。
- When the two stages coincide, use the duration mapped to attainment. Otherwise the guide takes the higher of the attainment estimate and the prior stage duration plus years already spent in the unfinished stage. Missing duration may lead to imputation in the _IM series.
- 个人自答涉及 QC3、QC5、KW01、WEDU 和历年信息。代答路径不同。报告提及部分中断访谈可能出现 −8（不适用），未证明该值一定出现在本列。须以实际文件的标签和频数核对负值，不能把缺失归为零年。
- Check proxy responses, routing and field-specific missing codes. The guide discusses −8 for some interrupted interviews. Its presence in this particular field remains unconfirmed.

[Additional technical report, §3.2.4](https://www.isss.pku.edu.cn/cfps/docs/2026-11/fea8c5f40ed44346b41ba4cf57df9d67.pdf) · [Education study, §3.2.5](https://www.mdpi.com/2076-328X/16/6/860)

Both copies of the guide distinguish the derived measure from the imputed measure. The study uses the lower-case label cfps2022eduy. Confirm the exact case and missing-value labels in the release used.

两份技术说明对综合年限与插补年限的区分一致。实证研究以小写字段名报告已完成年数。实际大小写、取值范围和缺失码须查手头版本，暂不指定统一上限。

**Coding example / 编码示例**

In section 3.2.4, primary school is coded 3 on the questionnaire and 2 in the harmonised education-stage variable. Both are category labels. Neither represents years completed. Locate the individual-file codebook under Documentation → Data documentation → Codebook and SAS value labels → CFPS2022.

技术报告第 3.2.4 节举例说明，问卷的“小学”编码为 3，教育阶段综合变量中转为 2。这两个数都表示类别，不能解释成上了三年或两年学。按“文档中心 → 数据文档 → Codebook 及 SAS 值标签 → CFPS2022”查找个人库代码本。

**Access / 申请与费用**

[Publication FAQ, 22 August 2024](https://www.isss.pku.edu.cn/cfps/cjwt/fbxg/1379028.htm) · [Fee evidence from a research article](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2026.1867171/full)

The provider confirms that researchers may share their own code after excluding identifying information and subprovincial geography. Refer readers to the provider for data. A publication covering 2014–2022 reports free access. It cannot establish today's terms.

项目组明确允许分享不包含可识别个人或省级以下地址信息的自编程序。数据请指向官方入口。一篇覆盖 2014 至 2022 年多个轮次的论文称数据免费，不能代替当前收费说明。

[Application guide](https://www.isss.pku.edu.cn/cfps/sjzx/gksj/) · [Project notice, 9 September 2022](https://www.isss.pku.edu.cn/cfps/cjwt/dz/1201867cfps1359416.htm)

The indexed application guide identifies two separate accounts and review before download for new applicants. The 2022 notice describes free public data on application. Check the product and price at the time of application. Neither source is a current tariff for restricted services.

项目申请指南索引显示两个平台账号不互通，新用户需审核后下载。2022 年项目说明提及公开数据可免费申请。现行费用仍须在申请时核对，限制类服务另查。

**Agreement dated 31 August 2026 · indexed text only / 2026 年 8 月 31 日协议，仅核对到索引文本**

|Clauses / 条款|Research practice|使用要求|
|---|---|---|
|1–2|Protect identity and credit CFPS wherever the data are used.|保护隐私，不探查身份，使用时注明来源。|
|3–4|Do not publish or transfer data, including lightly modified extracts. Obtain restricted geography through official channels.|不得公开或转交全部或部分数据，轻微改动也不例外。省级以下地址等限制信息须经官方渠道申请。|
|5|Keep raw and derived datasets out of external AI services, including API transfers.|不得通过上传、导入或接口将原始及衍生数据集传至外部人工智能服务。|
|6–7|Limit use to personal non-commercial academic or policy research. Email publication details to the team promptly.|仅限个人非营利学术或政策研究，及时邮件反馈发表信息。|

Confirm the version presented during registration before processing any data. 请在处理数据前核对注册时实际展示的协议版本。

## CGSS · 2015 · CSSD v2.0

[CSSD](https://cssd.ruc.edu.cn/dataset/70?versionNo=2.0) · [CGSS questionnaire in the EASS codebook](https://jgss.daishodai.ac.jp/research/codebook/EASS2015WorkLifeModuleCodebook.pdf#page=267) · [Questionnaire pp. 143–144](https://jgss.daishodai.ac.jp/english/research/codebook/EASS2015_Questionnaire_all.pdf#page=143)

The EASS volume reproduces the CGSS questionnaire. The following codes belong to the form. The harmonised EASS measures DEGREE and EDUCYRS require separate documentation. Check the native CSSD labels, storage type and missing codes before analysis.

以下为中英文问卷核对结果。问卷印刷编号保留前导零，发布文件的列名、存储类型和缺失码待核。跨国协调变量的编码不可直接替代中国问卷题号。

|A7a|English|中文|
|---|---|---|
|01 / 02|No schooling / traditional private school or literacy class|未上过学 / 私塾或扫盲班|
|03 / 04|Primary / junior secondary|小学 / 初中|
|05 / 06|Vocational / general upper secondary|职高 / 普高|
|07 / 08|Secondary specialised / technical school|中专 / 技校|
|09 / 10|Short-cycle tertiary, adult / regular|成人专科 / 普通专科|
|11 / 12|Bachelor level, adult / regular|成人本科 / 普通本科|
|13 / 14|Postgraduate or higher / other|研究生及以上 / 其他|

Codes 01 and 02 skip to A8a. Otherwise A7b records current attendance (1), dropout (2), leaving without graduation (3) or graduation (4). Keep category 14 separate. The numeric order does not define equal intervals.

01、02 跳至 A8a。其他情况查 A7b，1 在读、2 辍学或中退、3 肄业、4 毕业。结构性跳答须与拒答分开。14 单列处理，不应按最高等级排序或直接平均 A7a 编码。

**Access / 申请与费用**

[Identity verification](https://cssd.ruc.edu.cn/guide) · [Online subset service](https://cssd.ruc.edu.cn/terms_use) · [Licence](https://cssd.ruc.edu.cn/api/v1/hub/licenses/3/preview)

CSSD requires identity verification. The online subset service is free within the scope of the licence. Retain the non-commercial scope. Check restrictions on onward transfer, cross-border use, automated collection and model training, validation or testing. Follow the citation, deposit and deletion requirements.

已复查 CSSD 许可及实名认证说明。免费范围限经认证的在线子数据集服务。遵守非商业许可，核实转交、跨境、自动采集及模型训练、验证和测试限制，按要求引用、提交成果和销毁数据。

## CLHLS · 2008/09

|Product|Evidence and scope|
|---|---|
|[1998–2018 longitudinal data, V2](https://opendata.pku.edu.cn/dataset.xhtml?persistentId=doi%3A10.18170%2FDVN%2FWBO7LK&version=2.0)|[PKU file record 10357](https://opendata.pku.edu.cn/file.xhtml?fileId=10357) identifies the parent dataset and DOI. The overview file is marked 2.1. 目录保留纵向包，简介文件小版本与数据集引文分开记录。|
|[2008 cross-section](https://opendata.pku.edu.cn/dataset.xhtml?persistentId=doi%3A10.18170%2FDVN%2FZ6TVA0)|[Questionnaire, file 293](https://opendata.pku.edu.cn/file.xhtml?fileId=293&version=1.1) · [Codebook, file 292](https://opendata.pku.edu.cn/file.xhtml?fileId=292&version=1.1). File records verified. 横截面问卷和代码本已定位，未读到文件内的值标签。|
|[Published analysis](https://doi.org/10.1186/s12877-018-0785-4)|Methods, Education. The authors describe five bands and collapse the upper three for analysis. 研究样本的教育分组见下表。|

|Years attended / 上学年数|Descriptive counts / 描述人数|Analysis / 分析分组|
|---|---:|---|
|0|7,628|0|
|1–6|3,349|1–6|
|7–9|621|≥7|
|10–12|352|≥7|
|≥13|162|≥7|

The counts sum to 12,112, including 1,135 in the upper group. These are sample counts in the paper. Before recoding, confirm the exact longitudinal column, proxy and survival status, valid range and special values. Apply the upper threshold only to valid observations.

合计 12,112 人，其中 7 年及以上 1,135 人。这里是论文样本量。纵向合并库原列名、取值上限、代答及存活状态、特殊值均需对照原始字典。不得将未知、拒答等高值编码归入最高组。

**Access / 申请与费用**

[Longitudinal access statement](https://link.springer.com/article/10.1186/s12877-021-02690-0) · [Historical fee evidence](https://pmc.ncbi.nlm.nih.gov/articles/PMC3893304/) · [Longitudinal codebook record](https://opendata.pku.edu.cn/file.xhtml?fileId=10352&version=2.1)

The data availability statement identifies WBO7LK and describes submission of an agreement. The study team also described a signed agreement and free research access in an earlier publication. Neither document gives the current file-specific licence. The archive index identifies file 10352 as CLHLS_codebook 1998-2018.rar. Its contents remain unverified.

论文的数据可用性声明同时标明 WBO7LK 和提交协议的要求。早期项目论文亦说明签署协议后向学者免费提供数据。两者均未列出现行文件级许可。纵向代码本压缩包仅从索引定位至文件 10352，不能据此指定列名、缺失码或有效范围。

The 2008 cross-section lists one restricted file and a CLHLS group application. Its access terms require personal non-commercial research, protection of identity, attribution and deposit of resulting publications. Data transfers and republication are restricted. The displayed waiver does not settle access to restricted records. Current charges and permissions for the longitudinal package remain unconfirmed. The [platform handbook](https://opendata.pku.edu.cn/handbook.xhtml) was available only through indexed text.

横截面存档列出一个受限文件及用户组申请。访问条款涉及个人非商业学术或政策研究、隐私保护、引用、成果存档和禁止转交或公开数据。页面上的 CC0 字段不能单独证明受限记录可另行发布。历史免费说明仅作参考，纵向包现行费用和使用协议仍待核实。

**Longitudinal release / 纵向包** · [WBO7LK V2](https://opendata.pku.edu.cn/dataset.xhtml?persistentId=doi%3A10.18170%2FDVN%2FWBO7LK&version=2.0)

The indexed group application lists three restricted archives, including CLHLS_dataset_2008-2018_SPSS.rar. The separate codebook listing is not evidence of access to microdata. Record the file name, release and agreement date at application. Verify eligibility, fees, collaboration, publication and disposal terms before use.

纵向包索引所列用户组申请涉及三个受限压缩包，其中包括 2008–2018 年 SPSS 数据。单列代码本不等于微观数据开放。页面同时列出 CC0，不能据此推断受限文件可转交。申请时记录文件名、版次及协议日期，核对资格、费用、合作使用、发表和销毁要求。

[Evidence log / 来源台账](source-log.csv) · [References / 代表文献](../data/references.csv)
