# 目录编辑规范

## 计数与分类

一个持续的调查或独立研究计一个 series。不同轮次、文件、变量、翻译、软件子集和镜像均不增加项目数。独立抽样、有独立协议且独立发布的子研究才拆分。门户、数据存档、工具、代码包只作导航。每个项目指定一个主类，按下表从上往下判断，以实际发布产品的生成方式为准。一个数据产品如属试验随访，仍归入试验类。

|主类|界定与例子|必须复核的细节|
|---|---|---|
|trial 干预评估|围绕特定干预与对照设计采集，如 EEF 旗下单项试验|分配单位、组别、终点，真实或合成|
|indicator 汇总指标|仅发布地区、机构或国家统计序列|分子、分母、地区及口径变化|
|log 学习过程|主要测量源是行为或平台日志，如 OULAD|事件粒度、时窗、重复键|
|admin 行政记录|学籍、学校普查、机构报送或行政链接|覆盖范围、链接条件、去标识限制|
|panel 追踪研究|对相同个体或家庭跨期随访，如 CFPS|基线、追踪 ID、样本流失|
|assessment 标准化测评|以能力或学业测量为主，如 PISA|目标群体、抽样权重、合理值及技术报告|
|survey 其他调查|教师、家庭或学生专题问卷，如 TALIS|答题人、问卷模块、跳答规则|

原有十二个入口保留为浏览视角。国际测评、教师教学、儿童追踪、教育心理、高等教育、公平与流动、中国研究、教育技术、STEM、成人教育、宏观政策、教育干预允许交叉。比如 PISA 同时可查国际测评、STEM 和教育心理，只有一条项目身份。HTML 提供主类、获取方式和费用筛选，另可检索关键词。正式多标签索引待后续实现。地区指样本覆盖范围，不能由发布机构地址推断。

## 准入及退出

1. 相关性。至少能提出一个可用该数据回答的教育问题。综合调查必须指出教育变量。仅有论文结论或宣传图不收。
2. 可追溯性。提供方或受托存档有稳定入口。版本及测量须可在原问卷、技术报告、代码本或作者数据论文定位。搜索摘要或二次目录仅用于发现。
3. 可解释性。说明目标人群、设计、记录单位、时间范围、变量含义和一项误用风险。若某变量仅特定地区或模块可用，在 caution 标明。相同名称不构成测量等值证据。
4. 可获取性。注册、申请或安全环境可纳入，写清路径。收费与申请是不同维度，费用写入 fee，资格写入 terms 或 caution，未知不声称免费。无合法获取路径、来源不明、泄露的个人记录和未经授权的镜像排除。
5. 权利。仅收录原创摘要和稳定外链，不上传数据、受限代码本或整份问卷。许可明确须能在 policy 查到依据，无法确认专属许可时保留条款来源或标记 unverified。许可不明可作为导航，不推荐二次分发。合成练习材料只作附属资源。
6. 复核。发现线索 → 查重 → 核对文件版本及变量 → 对照两种语言 → 提交 PR。缺少必要证据留在 Issue。审核通过记 verified，并在 PR 写明复核人、日期和依据。单人维护可做第二遍复查并如实注明，不能宣称独立双审。
7. 变更。来源冲突优先该版提供方文档，未解决不升级。停发或迁址标 stale，保留替代入口和原 ID。隐私风险立即撤掉敏感链接，改用机构首页，复核后才恢复。

## 机器可读字段

一行对应一个项目版本、记录单位和代表性变量。组合键为 series + edition + unit.en + variable。unit.en 按该版统一拼写。本版限定每个 series 一行，变更此限制前先迁移数据模型。以下字段均必填。双语对象使用 en、zh。公开状态以文档复核为限。

|字段|含义与规则|
|---|---|
|series / title / provider|小写稳定 ID、双语正式名或译名、负责机构|
|edition / category|轮次或存档版本标识、上表主类。无原生轮次可用存档编号并说明|
|region / population / unit|三个双语对象，分别记录地理范围、抽样对象和一条记录代表什么|
|design|cross-section 横断面、repeated-cross-section 重复横断面、longitudinal 追踪、experiment 实验、quasi-experiment 准实验、event-log 行为日志、time-series 时间序列、mixed 混合|
|access|direct 直接获取、registration 注册、application 需审批、browser 公开汇总、portal 平台获取。多个条件选最严格步骤，其余写在说明里|
|rights|许可或条件代号。标为 unverified 表示尚未确认专属许可。另读 terms|
|entry / evidence / context|获取入口、变量依据、背景文档。均为公开 HTTPS 页面，后两者可同源|
|question / topic|双语研究问题和构念，避免把相关表述成因果|
|variable / locator|区分大小写的原变量名或指标 ID、双语文档位置或文件名|
|caution|双语解释边界及特殊获取条件|
|review / checked|documented 已核文档、verified 编辑复查、stale 待重核。日期 YYYY-MM-DD，只有实质复核后更新|

结构借鉴 [DDI Lifecycle](https://ddialliance.org/ddi-lifecycle) 的研究与变量层级和 [DataCite](https://datacite-metadata-schema.readthedocs.io/en/4.6/properties/version/) 的版本记录思路，未实现标准交换格式。后续拆出稳定产品 ID、采集期和复核人。多波次增多后分为项目、产品、测量三张表，通过 ID 联结。保留旧键映射，升级时比较项目数、变量数和全部外链。

## Field guide · 使用说明

The unit of selection is a study or published statistical series. One release and one example measure are shown per series. A release may be a survey cycle, file edition, platform subset or dated indicator series. No claim of latest release is made. Select an item based on population, unit and research design. Verify eligibility, fees, field coding and missing values with the provider before analysis. The project does not redistribute participant records. The citation is a discovery aid. Follow any required wording or persistent identifier in the source documentation.

每个研究项目或统计系列只选一条代表记录。版本可以是调查轮次、文件版次、平台子集或有时间范围的统计序列，不表示最新发布。引用线索用于回查原始版本，正式论文请按提供方规定署名、标明版本与实际下载日期。

|Field|Meaning / 含义|
|---|---|
|name, series|Display name and stable key / 显示名与稳定键|
|edition, citation|Selected release and reference pointer / 选定版本与数据引用线索|
|measure_type|field 数据字段、index 派生指数、family 变量组、item 问卷题号、construct 构念、measure 指标、file 文件。Only field and index are individual field candidates. Confirm spelling in the selected file. 只有字段和指数可作为单列候选，分析前仍需核对文件。|
|access|direct 直接下载、browser 汇总浏览、portal 提供方平台、registration 注册或认证、application 提交申请。Portal authentication may vary. 平台入口的登录条件可能变化。|
|fee|free 明确免费、conditional 非商业用途免费、historical 历史免费说明、unstated 公开页面未见收费说明、unconfirmed 缺少当前费用依据。Only the first two provide affirmative current evidence within scope. 仅前两类有适用范围内的免费依据。|
|rights, terms|Provider conditions or rights code and bilingual scope. Only explicit open licences are identified as such. 代号可表示协议、一般政策或许可，具体范围见双语说明。|
|entry, evidence, context|Provider route, measurement reference and research context / 入口、测量依据与研究背景|
|policy, fee_source, supplement|Pages consulted on use restrictions, fees and additional evidence. A page consulted does not guarantee permission or a stated price. 条款与费用核查页以及补充资料，核查页未必明确价格或授权。|
|source_limits|Roles supported only by indexed excerpts. none means no indexed-only roles. It does not imply a successful download. 仅有索引摘要的字段。none 只表示无此类字段。|
|checked, review|Date and stage of document review. All pilot records are documented. A second document check is recorded separately. There was no second reviewer or file-level replication. 核查日期与阶段，均为文档级，未作独立双审或复算。|

The [evidence log](source-log.csv) lists the query and URL for each source role reviewed. Page indicates that content was returned from the page or document, potentially in excerpts. Index indicates search excerpts only. A repeated supplementary URL defaults to the context page when no sixth source is needed. 检索日志按来源用途保存检索式。page 代表取得网页或文档内容，可能为节选。index 代表只取得索引内容。没有单独补充资料时 supplement 沿用 context。详细字段值见 [labels](../data/labels.json)。

## Editorial checks · 双语编辑与文献核查

|English|中文|
|---|---|
|Retain the official title, acronym, cycle, unit and case of field names. Mark translations as editorial when no official wording exists.|保留正式名称、缩写、轮次、单位和原字段大小写。无官方译名时视中文为编者译名。|
|Write a question the design can address. Match population, denominator, dates, geographic coverage and caveats across both languages.|研究问题须符合设计。两种语言核对总体、分母、时间、地区和限制。|
|Use measure_source to distinguish a dictionary, questionnaire, technical guide, metadata, data description or secondary article. Specify the table, section or item in locator. Verify response codes, skips and missing values before analysis.|用 measure_source 区分变量字典、问卷、技术指南、元数据、数据说明和二手论文。locator 注明表、章节或题号。分析前检查取值、跳答和缺失码。|
|Keep application, charges and reuse separate. Check the product licence and record exceptions to general policy. Never extend a fee waiver to another file or population.|区分申请资格、收费与再利用。核对产品许可及通用条款的例外。免费条件限于明确覆盖的文件及人群。|
|Check paper_title, paper_venue, paper_year and paper_doi against paper_source. Prefer first publication year. Retain the published title. Use citation for the dataset itself.|逐项到 paper_source 核对题名、刊物或会议、年份和论文 DOI。优先首次发表年，保留原题，数据引用另见 citation。|
|paper_role distinguishes wave, other, design, related and series. Explain the relationship in paper_scope. A shared wave does not establish use of the selected variable.|paper_role 依次区分含所选轮次、不同样本或版本、方法、关联产品、同一系列。paper_scope 说明具体关系。同轮次也须另核变量。|
|Record a browser inspection as browser. Retain index limits in both languages until the source is read. Keep unresolved material out of verified status.|浏览器直接查阅标为 browser。读到原文前两种语言均保留 index 限制。证据不足不得升级为 verified。|

For a correction, record the old and new evidence, date, affected release and reviewer in the PR. Keep the project ID stable when links change. Remove links exposing restricted records immediately.

纠错时在 PR 写明新旧依据、日期、受影响版本和复核人。迁址保留项目 ID。发现泄露受限记录的链接及时撤下。
