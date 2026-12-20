# Series, cycles and evidence · 轮次与证据

[Directory](../README.md) · [总目录](../README.zh-CN.md) · [PISA](../datasets/pisa.md) · [JSON index](../data/relations.json)

## Reading the index · 使用索引

[Catalogue](../data/catalog.json) retains one research example per series. [CSV](../data/catalog.csv) and the offline search cover these examples. [PISA](../data/pisa.json) adds the cycle records, document fingerprints and coding dictionaries. The [paper list](../data/references.csv) retains the original study scope.

目录、CSV 和离线检索仍按系列展示代表性研究。PISA 轮次文件另存原件指纹和编码字典。代表论文只关联到项目，使用哪一轮、哪一类样本应看论文范围。

|Table 表|Join 关联|Interpretation 解释|
|---|---|---|
|series|example → cycles, paper → references|One study, one selected example 每项目一个代表版本|
|cycles|series → series|Survey round or selected release 调查轮次或选定版本|
|files|cycle → cycles|Archive listed by OECD or logical source 文件包或逻辑来源|
|variables|file → files, construct → constructs|Field, family, measure or concept, as labelled 单列、题组、指标或概念|
|constructs|keyed by construct ID|Descriptive grouping only 主题分组不表明测量等值|
|references|variables.references → references|Form, codebook, import syntax or original evidence 题本、代码本、导入语法或原有依据|

From the repository root / 在仓库根目录运行

```python
import json
from pathlib import Path

db = json.loads(Path("data/relations.json").read_text(encoding="utf-8"))
for v in db["variables"].values():
    if v["construct"] == "belonging" and v["kind"] == "item":
        f = db["files"][v["file"]]
        print(db["cycles"][f["cycle"]]["edition"], f["name"], v["name"],
              [db["references"][k]["url"] for k in v["references"]])
```

## Evidence boundaries · 证据范围

- The 29 logical sources retain the reviewed unit and provider route. An example ID is a stable slot. Read its edition before citing. A logical source makes no claim about a physical filename.
- 其余 29 项保留原有观测单位与来源，逻辑来源不推断实际文件名。引用前核对 example 对应的版本。
- PISA covers selected student variables in the international main survey. The 2000 guide uses the reading archive. The guides compare original forms, codebooks and, through 2012, SPSS import instructions. Archive names come from the provider listing. No participant records were inspected or redistributed.
- PISA 核查国际主调查学生卷的选定变量。2000 年定位阅读数据包，至 2012 年另查 SPSS 导入语法。文件名来自官方清单，未读取或分发个人级记录。各地改编、其他问卷与认知测验不在此次范围内。
- Resolve values and special keys against the corresponding dictionaries in pisa.json. PDF page and spreadsheet row numbers start at one. The DOC uses question numbers. Special labels follow the source, with numeric equivalents for software missing values. Inspect system missing, routing, weights and design before analysis. Matching field names alone do not establish trend comparability.
- 按同名字典解析 values 与 special。PDF 页序与工作表行号从 1 起算，DOC 用题号。特殊码记录数值表示，软件中可能另用缺失标签。分析前须核对系统缺失、跳答、分卷、权重与抽样设计。跨轮次比较还须检查量尺和测量等值性。
## PISA public use files · 专项使用条件

[Registration and terms · 登记与条款](../datasets/pisa.md) · [Rights · 权利说明](../NOTICE.md)

The current PUF form covers the institution, requester and permitted users. Supply institutional contacts and project information. Read the notice before agreeing. Sections 1–4 restrict sharing and linkage, require safeguards and prompt incident reporting, and specify attribution for non-identifying results. Check sections 5–9 for liability, disputes and changes. The catalogue policy field keeps the general OECD source. Each PISA cycle links to the specific current terms in the relational index. These conditions do not establish historical agreements or questionnaire reproduction rights.

现行 PUF 表单适用于机构、申请者及获准使用者。登记前阅读个人信息告知，按要求填写机构、联系方式和项目资料。第 1–4 节禁止向第三方提供数据、识别性链接与再识别，要求安全保管，发现再识别风险应通知 OECD，实际或疑似安全事件须立即报告。发表汇总结果须防止识别学生或学校，并按第 3 节署名。第 5–9 节涉及责任、争议与条款修订。原目录 policy 保留通用条款，关联索引各轮 policy 指向现行专项表单。不能据此追溯历年协议或推定问卷转载权。

## Maintenance · 维护

Edit the two source JSON files, run `python3 scripts/catalog.py --write`, then `bash tests/regression.sh`. Check the original bytes against SHA-256 before reusing a locator. Document changes require a fresh reading.

修改源目录或轮次文件后重新生成并回归。文档校验值对应下载原件，文件变化后应重读内容并复核定位。原有[来源台账](source-log.csv)和[链接快照](link-audit.csv)保留原审查范围。
