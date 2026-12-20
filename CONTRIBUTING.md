# Contributing · 贡献指南

English and Chinese are both welcome. You can suggest a correction without editing code.<br>
欢迎使用中文或英文，无需编写代码即可提出修订。

## Choose a route · 选择提交方式

Open **Issues → New issue** and choose a form. Search for the acronym, DOI and provider first. One issue should cover one study or one reproducible problem.<br>
请先按简称、DOI 和提供方查重，再从 **Issues → New issue** 选择表单。每条建议聚焦一个项目或一个可复现的问题。

|Form / 表单|Minimum information / 基本信息|
|---|---|
|Suggest a dataset / 推荐数据库|Official entry, release, population, educational question and a measure locator. 官方入口、版本、对象、教育研究问题与测量位置。|
|Correct a record / 修订条目|Study, affected field, proposed change and source. For dead links, give the study and old address. 项目、字段、修订建议与依据。失效链接只需项目名称和旧地址。|
|Report a problem / 功能反馈|Language, environment, steps, expected and observed results. 语言、使用环境、复现步骤及预期与实际结果。|

Disclose any relationship with the provider. Never upload respondent data, restricted forms, private correspondence, keys, signed URLs or screenshots containing personal information. For a sensitive disclosure, contact a maintainer privately without attaching the underlying material.

请披露与提供方的关系。禁止上传受访者数据、受限问卷、私人通信、密钥、临时签名链接或含个人信息的截图。涉及隐私泄露时请私下告知维护者，勿附敏感材料。

## Review a study · 条目要求

1. Keep one stable series ID. Identify the exact wave, file, sample and unit. Preserve distinctions between a series and the product being described.<br>
   同一项目沿用稳定 ID。标明轮次、文件、样本及记录单位，区分整个项目与所选数据产品。
2. Locate the measure in the provider’s instrument or documentation. Give the table, section, item or field. Flag unconfirmed coding, translations and derived variables.<br>
   优先核对原问卷和技术文档，注明表、章节、题号或字段。标注待核编码、译名和派生变量。
3. Separate eligibility, charges and redistribution rights. Cite the applicable terms. Leave unresolved conditions visible. Review CSSD sources individually, without bulk requests.<br>
   分开核实资格、费用与再分发权，注明条款依据，保留未决限制。CSSD 逐项查阅，禁止批量请求。
4. Verify the paper title and DOI. Explain whether the paper covers the selected sample, another release or the study design. Write the question and cautions in both languages.<br>
   核实题名与 DOI，说明论文涉及所选样本、其他版本还是研究设计。研究问题与注意事项须中英文对应。

## Commit privacy · 提交隐私

Check your Git author and committer addresses before committing. If you want to keep your contact address private, configure the GitHub no-reply address shown in your email settings for this clone. Cloning a repository does not copy its local Git identity settings.

提交前核对 Git 作者和提交者的邮箱。如需保护个人邮箱，请在当前克隆中配置 GitHub 邮箱设置页所列的隐私邮箱。克隆不会继承原工作区的本地 Git 身份设置。

## Submit a pull request · 提交修改

Edit [catalogue records](data/catalog.json) and [source mappings](docs/source-log.csv). Keep the six source roles aligned. Edit the page generator and HTML template for presentation changes. Review each new domain before updating the host list. Do not edit the exported CSV files, either homepage or the offline catalogue by hand.

编辑[目录源数据](data/catalog.json)及[来源台账](docs/source-log.csv)，同步六类证据用途。页面调整请修改生成脚本及 HTML 模板。新增域名须先核对归属。不要直接修改导出的 CSV、双语主页或离线目录。

Use Python 3.10 or newer, Node.js 20 or newer and Bash. From the repository root on Linux or macOS, run the following commands.<br>
在 Linux 或 macOS 仓库根目录使用 Python 3.10 以上版本、Node.js 20 以上版本与 Bash 运行以下命令。

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install PyYAML==6.0.3 jsonschema==4.26.0
python3 scripts/catalog.py --write
bash tests/regression.sh
git diff --stat
```

The first edition contains 30 series. Suggest additional series through Issues first. An expansion requires a reviewed change to the edition count, release tests and overview. Do not remove a check to make a proposal pass.

首版收录 30 项。新增系列请先提交 Issue。扩容时同步审核条目数、发布测试和项目简介。不得为通过测试而删除校验。

Include the source changes, refreshed exports and a [changelog](CHANGELOG.md) entry for user-visible changes. Maintainers check evidence, bilingual parity and tests. An incomplete proposal can remain open until the missing evidence is available. Contribute only work you are entitled to share under the [MIT licence](LICENSE), subject to [the rights notice](NOTICE.md).

提交源文件及重新导出的文件。影响读者的变化请补充[版本记录](CHANGELOG.md)。维护者核查来源、双语一致性及测试。资料缺失的建议可保留待补。仅提交有权按 [MIT 许可](LICENSE)分享的内容，并遵守[权利说明](NOTICE.md)。

[Editorial guide / 编辑规范](docs/standards.md) · [Maintenance / 维护手册](docs/maintenance.md)

## Survey cycles · 调查轮次

Edit [PISA source records](data/pisa.json) and follow the [model](docs/model.md). Regenerate the study guides and relational index with the catalogue. For a live comparison of public document hashes, run `python3 scripts/check_pisa.py` with curl installed. Investigate any mismatch before updating a fingerprint.

请按[数据结构](docs/model.md)维护轮次源记录。详情页和关联索引随目录一并生成。安装 curl 后可运行上述命令在线比对文档指纹。出现差异时先核实响应和版本，再更新校验值。
