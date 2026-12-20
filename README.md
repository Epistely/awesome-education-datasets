<a id="directory"></a>

![Epistely](assets/banner.svg)

# Awesome Education Datasets

English · [简体中文](README.zh-CN.md) · [Contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [v1.0.0](VERSION)

Explore **30 studies and statistical series** across education, psychology and the social sciences. Each entry pairs a research question with a specific release, a measure, access conditions and a published example.

[Catalogue CSV](data/catalog.csv) · [Papers and DOIs](data/references.csv) · [Offline search](catalog.html) · [JSON](data/catalog.json) · [Schema](data/schema.json)

## Browse by study type

[Assessments](#cat-assessment) · [Surveys](#cat-survey) · [Longitudinal studies](#cat-panel) · [Administrative data](#cat-admin) · [Intervention trials](#cat-trial) · [Learning analytics](#cat-log) · [Indicators](#cat-indicator)

Select a study below to see its documentation. To search by topic, variable or DOI, download the HTML file and open it in a browser.

## Start with a question

|Research question|Where to start|What to check|
|---|---|---|
|How do students experience school belonging?|[PISA 2022](#ds-pisa)|Check BELONG and the survey weights. [PISA 2025 files](https://www.oecd.org/en/data/datasets/pisa-2025-database.html)|
|How do Chinese surveys measure education?|[CFPS](#ds-cfps) · [CGSS](#ds-cgss) · [CLHLS](#ds-clhls)|Compare [completed years, level attended and grouped years](docs/china.md).|
|When do learners use course materials?|[OULAD](#ds-oulad)|Daily clicks measure interactions. They cannot establish time on task.|

**Before analysis** · Match the release, population and unit of observation to your question. Check field names, missing codes and weights. The example paper may cover a different sample. [Editorial guide](docs/standards.md) · [Evidence log](docs/source-log.csv)

**Access and reuse** · Unstated fees do not imply free access. Check the current agreements for [CFPS](#ds-cfps) and [CLHLS](#ds-clhls). Permission to analyse data does not establish redistribution rights.

<a id="cat-assessment"></a>

## Assessments · 6

|Study|Release|Example measure|Access|Fees|
|---|---|---|---|---|
|[PISA](#ds-pisa)|2022|School belonging|Direct download|Free|
|[TIMSS](#ds-timss)|2023 · G4 · Ed. 1|Mathematics benchmarks|Direct download|Free|
|[PIRLS](#ds-pirls)|2021 · Ed. 2|Overall reading|Direct download|Free|
|[ICCS](#ds-iccs)|2022 · Ed. 2|Civic knowledge|Direct download|Fee not stated|
|[ICILS](#ds-icils)|2023 · Ed. 2|Computer and information literacy|Direct download|Fee not stated|
|[PIAAC](#ds-piaac)|2023 · Cycle 2|Adult literacy|Direct download|Free|

<a id="cat-survey"></a>

## Surveys · 5

|Study|Release|Example measure|Access|Fees|
|---|---|---|---|---|
|[TALIS](#ds-talis)|2018 · ISCED 2|Teacher job satisfaction|Direct download|Free|
|[SSES](#ds-sses)|2023 · Round 2|Persistence|Application|Fee unconfirmed|
|[HBSC](#ds-hbsc)|2021/22 · Browser|Schoolwork pressure|Public tables|Fee not stated|
|[GSHS](#ds-gshs)|2015 · IDN v01 · Java|Bullying modality|Provider portal|Fee unconfirmed|
|[CGSS](#ds-cgss)|2015 · CSSD v2.0|Highest level attended|Registration|Free for non-commercial use|

<a id="cat-panel"></a>

## Longitudinal studies · 6

|Study|Release|Example measure|Access|Fees|
|---|---|---|---|---|
|[CFPS](#ds-cfps)|2022|Years of schooling|Application|Fee unconfirmed|
|[CEPS](#ds-ceps)|2013/14 · CSSD v1.0 · G9|Educational aspirations|Registration|Free for non-commercial use|
|[CHARLS](#ds-charls)|2011 · Baseline|Highest educational level|Application|Fee unconfirmed|
|[CLHLS](#ds-clhls)|1998–2018 · V2 · 2008/09|Schooling in later-life research|Application|Historically free|
|[MCS](#ds-mcs)|2015–16 · Sweep 6 · SN 8156|Happiness with schoolwork|Registration|Free for non-commercial use|
|[NLSY97](#ds-nlsy97)|1997–2021 · R1–20|Highest grade completed|Provider portal|Free|

<a id="cat-admin"></a>

## Administrative data · 3

|Study|Release|Example measure|Access|Fees|
|---|---|---|---|---|
|[IPEDS](#ds-ipeds)|Fall 2023 · Final|Attendance status and study level|Direct download|Fee not stated|
|[CCD](#ds-ccd)|2022/23 · v1a|School enrolment|Direct download|Fee not stated|
|[DfE-SPC](#ds-dfe-spc)|2023/24|Free school meal eligibility|Direct download|Fee not stated|

<a id="cat-trial"></a>

## Intervention trials · 3

|Study|Release|Example measure|Access|Fees|
|---|---|---|---|---|
|[STARS](#ds-stars)|2019 · Endline v01|Mathematics section score|Provider portal|Fee unconfirmed|
|[EGRS-II](#ds-egrs-ii)|2019 · Wave 4 · v01|English oral reading fluency|Application|Fee unconfirmed|
|[SIHR](#ds-sihr)|2012 · Round 4 · v02|Highest grade completed|Provider portal|Fee unconfirmed|

<a id="cat-log"></a>

## Learning analytics · 4

|Study|Release|Example measure|Access|Fees|
|---|---|---|---|---|
|[OULAD](#ds-oulad)|UCI 349 · 2015|Daily resource interactions|Direct download|Free|
|[EdNet](#ds-ednet)|KT1|Response time|Direct download|Fee not stated|
|[ASSISTments](#ds-assistments)|2009/10 · Skill Builder|First-attempt success|Provider portal|Fee not stated|
|[EPM](#ds-epm)|UCI 346 · 2015|Exercise sequence|Direct download|Fee not stated|

<a id="cat-indicator"></a>

## Indicators · 3

|Study|Release|Example measure|Access|Fees|
|---|---|---|---|---|
|[WDI](#ds-wdi)|SE.SEC.ENRR · 1970–2025|Gross secondary enrolment ratio|Direct download|Free|
|[UIS](#ds-uis)|SDG 4.1.2 · 2026-11 bulk|Completion rate|Direct download|Free|
|[HDRO](#ds-hdro)|HDR 2025 · 1990–2023|Mean years of schooling|Direct download|Fee not stated|

## Study notes

<a id="ds-pisa"></a>

### PISA · Programme for International Student Assessment

**How connected do students feel to their school?**

2022 · Participating systems · 15-year-old students · Repeated cross-section<br>
Unit of observation · Student

**Measurement**　`BELONG` · Derived index · Data documentation<br>
Volume II, ST034 student item block

The six items and the derived BELONG index refer to PISA 2022 here. The PISA 2025 database provides public files in SAS and SPSS formats. Check its codebook, item wording and scale comparability before comparing cycles. The 2025 technical report is still a draft.

**Access**　Direct download · Free<br>
OECD §3 requires attribution, including downstream attribution. Check dataset and third-party exceptions.

[Provider](https://www.oecd.org/en/data/datasets/pisa-2022-database.html) · [Measure](https://www.oecd.org/en/publications/pisa-2022-results-volume-ii_a97db61c-en/full-report/component-15.html) · [Context](https://www.oecd.org/en/publications/pisa-2022-results-volume-iv_5a849c2a-en/full-report/component-7.html) · [Terms](https://www.oecd.org/en/about/terms-conditions.html) · [Fees](https://www.oecd.org/en/about/news/press-releases/2024/07/oecd-data-publications-and-analysis-become-freely-accessible.html) · [PISA 2025 database and codebook](https://www.oecd.org/en/data/datasets/pisa-2025-database.html)

**Dataset reference**<br>
OECD. Programme for International Student Assessment (2022). https://www.oecd.org/en/data/datasets/pisa-2022-database.html

**Selected publication · Includes selected cycle**<br>
[Cross-Economy Stability of Predictor Rankings for Adolescent School Belonging and Mathematics Anxiety: An Explainable Machine-Learning Analysis of PISA 2022](https://doi.org/10.3389/fpsyg.2026.1875261)<br>
*Frontiers in Psychology* (2026) · DOI `10.3389/fpsyg.2026.1875261` · [Publication record](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2026.1875261/abstract)

PISA 2022, belonging and mathematics anxiety.

Document review 2026-12-20　 ·　 [Assessments](#cat-assessment) · [Back to top](#directory)

---

<a id="ds-timss"></a>

### TIMSS · Trends in International Mathematics and Science Study

**Which mathematics benchmarks do fourth graders reach?**

2023 · G4 · Ed. 1 · Participating systems · Grade 4 · Repeated cross-section<br>
Unit of observation · Student

**Measurement**　`ASMIBM01–05` · Variable family · Technical guide<br>
User guide, search ASMIBM01

Five benchmark classifications correspond to five plausible values. Use the entire set with survey weights.

**Access**　Direct download · Free<br>
IEA repository agreement applies. Check permissions before reproducing test content or redistributing files.

[Provider](https://www.iea.nl/data-tools/repository/timss) · [Measure](https://www.iea.nl/sites/default/files/2025-02/T23_UG-International-Database.pdf) · [Context / Supplement](https://www.iea.nl/node/4611) · [Terms](https://www.iea.nl/sites/default/files/data-repository/Disclaimer_and_License_Agreement.pdf) · [Fees](https://ilsa-gateway.org/studies/data/1698)

**Dataset reference**<br>
IEA / Boston College. Trends in International Mathematics and Science Study (2023 · G4 · Ed. 1). https://doi.org/10.58150/IEA_TIMSS_2023_G4_data_edition_1

**Selected publication · Different sample or release**<br>
[The relations between motivation and mathematics achievement: a cross-cultural study of Asia-Pacific jurisdictions using TIMSS 2023 data](https://doi.org/10.1007/s11858-026-01773-9)<br>
*ZDM – Mathematics Education* (2026) · DOI `10.1007/s11858-026-01773-9` · [Publication record](https://link.springer.com/article/10.1007/s11858-026-01773-9)

TIMSS 2023 Grade 8 in five systems. This entry selects Grade 4.

Document review 2026-12-20　 ·　 [Assessments](#cat-assessment) · [Back to top](#directory)

---

<a id="ds-pirls"></a>

### PIRLS · Progress in International Reading Literacy Study

**How does reading achievement vary across systems?**

2021 · Ed. 2 · Participating systems · Fourth-grade target population · Repeated cross-section<br>
Unit of observation · Student

**Measurement**　`ASRREA01–05` · Variable family · Technical guide<br>
IDB Analyzer manual, overall reading PV set

Use all five values. Check each system’s testing date and grade before comparison.

**Access**　Direct download · Free<br>
IEA repository agreement applies. Check permissions before reproducing test content or redistributing files.

[Provider](https://www.iea.nl/data-tools/repository/pirls) · [Measure](https://www.iea.nl/sites/default/files/2025-01/Manual-for-the-IDB-Analyzer-%28Version%205%200%29.pdf) · [Context](https://www.ilsa-gateway.org/studies/measures/1697) · [Terms](https://www.iea.nl/sites/default/files/data-repository/Disclaimer_and_License_Agreement.pdf) · [Fees](https://www.ilsa-gateway.org/studies/data/1697) · [Supplement](https://www.iea.nl/data-tools/repository-direct/1970?cycle=1036)

**Dataset reference**<br>
IEA / Boston College. Progress in International Reading Literacy Study (2021 · Ed. 2). https://doi.org/10.58150/PIRLS_2021_edition_2_including_Log-file_data

**Selected publication · Includes selected cycle**<br>
[The interplay between students’ home literacy environment, reading attitudes and comprehension: a serial mediation analysis using PIRLS 2021-data](https://doi.org/10.1186/s40536-024-00233-8)<br>
*Large-scale Assessments in Education* (2024) · DOI `10.1186/s40536-024-00233-8` · [Publication record](https://link.springer.com/article/10.1186/s40536-024-00233-8)

PIRLS 2021, Flemish sample only.

Document review 2026-12-20　 ·　 [Assessments](#cat-assessment) · [Back to top](#directory)

---

<a id="ds-iccs"></a>

### ICCS · International Civic and Citizenship Education Study

**How does civic knowledge vary between schools?**

2022 · Ed. 2 · Participating systems · Usually Grade 8, subject to age rules · Repeated cross-section<br>
Unit of observation · Student

**Measurement**　`PV1CIV–PV5CIV` · Variable family · Technical guide<br>
International database guide, search PV1CIV

Account for school clustering and all plausible values. Some fields require special access.

**Access**　Direct download · Fee not stated<br>
IEA repository agreement applies. Check permissions before reproducing test content or redistributing files.

[Provider / Fees](https://www.iea.nl/data-tools/repository/iccs) · [Measure](https://www.iea.nl/sites/default/files/2024-02/ICCS2022_UG_Chapters_Final.pdf) · [Context](https://www.ilsa-gateway.org/studies/designs/1759) · [Terms](https://www.iea.nl/sites/default/files/data-repository/Disclaimer_and_License_Agreement.pdf) · [Supplement](https://ilsa-gateway.org/studies/data/1759)

**Dataset reference**<br>
IEA. International Civic and Citizenship Education Study (2022 · Ed. 2). https://doi.org/10.58150/ICCS_2022_data_edition_2_including_process_data

**Selected publication · Includes selected cycle**<br>
[Tolerancia política y conocimiento cívico en estudiantes colombianos: un análisis a partir de los resultados del estudio internacional de educación cívica y formación ciudadana 2022](https://doi.org/10.21676/23897856.6850)<br>
*Praxis* (2025) · DOI `10.21676/23897856.6850` · [Publication record](https://revistas.unimagdalena.edu.co/index.php/praxis/en/article/view/6850)

Colombia, ICCS 2022 civic knowledge and tolerance.

Document review 2026-12-20　 ·　 [Assessments](#cat-assessment) · [Back to top](#directory)

---

<a id="ds-icils"></a>

### ICILS · International Computer and Information Literacy Study

**How does digital information literacy differ across schools?**

2023 · Ed. 2 · Participating systems · Eighth year of schooling, with local exceptions · Repeated cross-section<br>
Unit of observation · Student

**Measurement**　`PV1CIL–PV5CIL` · Variable family · Technical guide<br>
User guide, achievement test scores

Use all five values. Computational thinking has a separate scale and participation rules.

**Access**　Direct download · Fee not stated<br>
IEA repository agreement applies. Check permissions before reproducing test content or redistributing files.

[Provider / Fees](https://www.iea.nl/data-tools/repository/icils) · [Measure](https://www.iea.nl/sites/default/files/2025-02/ICILS_2023_User_Guide.pdf) · [Context](https://www.ilsa-gateway.org/studies/designs/1661) · [Terms](https://www.iea.nl/sites/default/files/data-repository/Disclaimer_and_License_Agreement.pdf) · [Supplement](https://ilsa-gateway.org/studies/data/1661)

**Dataset reference**<br>
IEA. International Computer and Information Literacy Study (2023 · Ed. 2). https://doi.org/10.58150/ICILS_2023_data_2

**Selected publication · Includes selected cycle**<br>
[ICILS 2023: Predictors Associated with Digital Competence Performance of Spanish Students in Secondary Education](https://doi.org/10.1007/s10758-025-09935-6)<br>
*Technology, Knowledge and Learning* (2026) · DOI `10.1007/s10758-025-09935-6` · [Publication record](https://uam.scimarina.org/en/ipublic/item/10674415)

ICILS 2023 in Spain.

Document review 2026-12-20　 ·　 [Assessments](#cat-assessment) · [Back to top](#directory)

---

<a id="ds-piaac"></a>

### PIAAC · Survey of Adult Skills

**How does literacy vary by age group?**

2023 · Cycle 2 · Participating systems · Non-institutionalised residents aged 16–65 · Repeated cross-section<br>
Unit of observation · Person

**Measurement**　`PVLIT1–PVLIT10` · Variable family · Technical guide<br>
Data analysis manual, search PVLIT1

Combine ten plausible values with design weights. Age contrasts can also reflect cohort differences.

**Access**　Direct download · Free<br>
OECD §3 requires attribution, including downstream attribution. Check dataset and third-party exceptions.

[Provider](https://www.oecd.org/en/data/datasets/piaac-2nd-cycle-database.html) · [Measure](https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/03/survey-of-adult-skills-2023-data-analysis-manual_07d531f6/25a87a9d-en.pdf) · [Context / Supplement](https://www.oecd.org/en/about/programmes/piaac/piaac-frequently-asked-questions-faqs.html) · [Terms](https://www.oecd.org/en/about/terms-conditions.html) · [Fees](https://www.oecd.org/en/about/news/press-releases/2024/07/oecd-data-publications-and-analysis-become-freely-accessible.html)

**Dataset reference**<br>
OECD. Survey of Adult Skills (2023 · Cycle 2). https://www.oecd.org/en/data/datasets/piaac-2nd-cycle-database.html

**Selected publication · Includes selected cycle**<br>
[Literacy scores in majority and minority languages across nine countries: an exploratory and predictive study](https://doi.org/10.1186/s40536-026-00334-6)<br>
*Large-scale Assessments in Education* (2026) · DOI `10.1186/s40536-026-00334-6` · [Publication record](https://link.springer.com/article/10.1186/s40536-026-00334-6)

Compares literacy by language across two cycles, including 2022–23.

Document review 2026-12-20　 ·　 [Assessments](#cat-assessment) · [Back to top](#directory)

---

<a id="ds-talis"></a>

### TALIS · Teaching and Learning International Survey

**How satisfied are teachers with their work?**

2018 · ISCED 2 · Participating systems · Lower secondary teachers · Repeated cross-section<br>
Unit of observation · Teacher

**Measurement**　`T3JOBSA` · Derived index · Technical guide<br>
Technical report, composite T3JOBSA

Keep the composite distinct from satisfaction with profession and work environment subscales.

**Access**　Direct download · Free<br>
OECD §3 requires attribution, including downstream attribution. Check dataset and third-party exceptions.

[Provider](https://www.oecd.org/en/data/datasets/talis-2018-database.html) · [Measure](https://www.oecd.org/content/dam/oecd/en/about/programmes/edu/talis/talis2018supportmaterials/TALIS_2018_Technical_Report.pdf) · [Context / Supplement](https://www.oecd.org/content/dam/oecd/en/about/programmes/edu/talis/talis2018supportmaterials/TALIS_2018-TALIS_Starting_Strong_2018_User_Guide.pdf) · [Terms](https://www.oecd.org/en/about/terms-conditions.html) · [Fees](https://www.oecd.org/en/about/news/press-releases/2024/07/oecd-data-publications-and-analysis-become-freely-accessible.html)

**Dataset reference**<br>
OECD. Teaching and Learning International Survey (2018 · ISCED 2). https://www.oecd.org/en/data/datasets/talis-2018-database.html

**Selected publication · Includes selected cycle**<br>
[Career Motivation and Job Satisfaction in Türkiye: Mediating Role of Teacher İnnovativeness and İnstructional Practice](https://doi.org/10.1007/s40299-024-00846-1)<br>
*The Asia-Pacific Education Researcher* (2024) · DOI `10.1007/s40299-024-00846-1` · [Publication record](https://link.springer.com/article/10.1007/s40299-024-00846-1)

TALIS 2018 teachers in Türkiye. Check the exact satisfaction scale.

Document review 2026-12-20　 ·　 [Surveys](#cat-survey) · [Back to top](#directory)

---

<a id="ds-sses"></a>

### SSES · Survey on Social and Emotional Skills

**How does persistence vary among participating sites?**

2023 · Round 2 · 16 sites · Age 15 and optional age 10 cohort · Repeated cross-section<br>
Unit of observation · Student

**Measurement**　`Persistence` · Construct · Data documentation<br>
Task performance domain, see student codebook

Only six sites assessed age 10. Submit the OECD form for data. Assessment items remain confidential.

**Access**　Application · Fee unconfirmed<br>
Researchers must submit the access form and follow the SSES terms. Do not share confidential items.

[Provider / Terms / Fees](https://www.oecd.org/en/data/datasets/SSES-Round-2-Database.html) · [Measure](https://www.oecd.org/content/dam/oecd/en/about/programmes/edu/survey-on-social-and-emotional-skills/site-note-r2-2d-report/Site%20note%20China2%202024.pdf) · [Context / Supplement](https://www.oecd.org/content/dam/oecd/en/publications/reports/2025/05/oecd-survey-on-social-and-emotional-skills-2023-technical-report_06401f20/c37f1703-en.pdf)

**Dataset reference**<br>
OECD. Survey on Social and Emotional Skills (2023 · Round 2). https://www.oecd.org/en/data/datasets/SSES-Round-2-Database.html

**Selected publication · Includes selected cycle**<br>
[The Moderating Role of School Relational Climate in the Association Between School Victimization and Adolescents’ Life Satisfaction: A Multilevel Study across 14 Countries](https://doi.org/10.1007/s11482-026-10567-w)<br>
*Applied Research in Quality of Life* (2026) · DOI `10.1007/s11482-026-10567-w` · [Publication record](https://link.springer.com/article/10.1007/s11482-026-10567-w)

SSES 2023 school climate and well-being. It does not validate the persistence field.

Document review 2026-12-20　 ·　 [Surveys](#cat-survey) · [Back to top](#directory)

---

<a id="ds-hbsc"></a>

### HBSC · Health Behaviour in School-aged Children

**Which age groups report higher schoolwork pressure?**

2021/22 · Browser · Europe, Central Asia and Canada · Ages 11, 13 and 15 · Repeated cross-section<br>
Unit of observation · Jurisdiction × age × gender

**Measurement**　`Schoolwork pressure` · Published indicator · Indicator or table definition<br>
Data browser, Schoolwork pressure

These are group estimates. Individual records and their access terms are separate.

**Access**　Public tables · Fee not stated<br>
No specific redistribution licence confirmed for this product. Use the provider link and check terms before reuse.

[Provider / Measure / Fees](https://data-browser.hbsc.org/measure/schoolwork-pressure/) · [Context / Terms / Supplement](https://www.hbsc.org/data/)

**Dataset reference**<br>
HBSC network / WHO Europe. Health Behaviour in School-aged Children (2021/22 · Browser). https://data-browser.hbsc.org/measure/schoolwork-pressure/

**Selected publication · Includes selected cycle**<br>
[The Association Between Schoolwork Pressure and Overweight/Obesity in Swedish Schoolchildren Across Different Socioeconomic Groups](https://doi.org/10.1111/ijpo.70067)<br>
*Pediatric Obesity* (2026) · DOI `10.1111/ijpo.70067` · [Publication record](https://onlinelibrary.wiley.com/doi/10.1111/ijpo.70067)

Swedish HBSC samples include 2021/22. The paper uses survey data beyond the browser summaries.

Document review 2026-12-20　 ·　 [Surveys](#cat-survey) · [Back to top](#directory)

---

<a id="ds-gshs"></a>

### GSHS · Global School-based Student Health Survey

**What type of bullying was most frequent in the past 30 days?**

2015 · IDN v01 · Java · Indonesia, Java file · Students in grades 7–12 · Cross-section<br>
Unit of observation · Student

**Measurement**　`Q21` · Questionnaire item · Variable dictionary<br>
IDN2015_Public_Use_Java, Q21 response options

Use the literal question and categories. Do not extrapolate this regional file to the whole country.

**Access**　Provider portal · Fee unconfirmed<br>
Non-commercial, not-for-profit public health only. Credit the source, share planned publications with WHO in advance and offer the survey coordinator co-authorship.

[Provider / Context / Terms / Fees / Supplement](https://extranet.who.int/ncdsmicrodata/index.php/catalog/489/study-description) · [Measure](https://extranet.who.int/ncdsmicrodata/index.php/catalog/489/variable/F3/V165?name=Q21)

**Dataset reference**<br>
WHO / CDC / Indonesia. Global School-based Student Health Survey (2015 · IDN v01 · Java). https://extranet.who.int/ncdsmicrodata/index.php/catalog/489/study-description

**Selected publication · Includes selected cycle**<br>
[Prevalence and correlates of being bullied among adolescents in Indonesia: results from the 2015 Global School-based Student Health Survey](https://doi.org/10.1515/ijamh-2019-0064)<br>
*International Journal of Adolescent Medicine and Health* (2019) · DOI `10.1515/ijamh-2019-0064` · [Publication record](https://pubmed.ncbi.nlm.nih.gov/31393832/)

Indonesia 2015 survey. National analysis, not a Java-only estimate.

Document review 2026-12-20　 ·　 [Surveys](#cat-survey) · [Back to top](#directory)

---

<a id="ds-cgss"></a>

### CGSS · Chinese General Social Survey

**How does the highest level of education attended vary across birth cohorts?**

2015 · CSSD v2.0 · China · Adult respondents · Repeated cross-section<br>
Unit of observation · Person

**Measurement**　`A7a` · Questionnaire item · Questionnaire<br>
CGSS 2015 questionnaire in the EASS codebook, A7a and A7b

A7a includes current enrolment. Codes 01 and 02 skip A7b. Code 14 means other. Check A7b for graduation and verify released value labels before recoding.

**Access**　Registration · Free for non-commercial use<br>
Verify identity and follow the non-commercial licence. The online subset service is free. No onward sharing, public posting of substantive data, automated harvesting or AI training, validation or testing. Check cross-border permission, citation, deposit and deletion duties.

[Coding and permitted uses](docs/china.md)

[Provider](https://cssd.ruc.edu.cn/dataset/70?versionNo=2.0) · [Measure](https://jgss.daishodai.ac.jp/research/codebook/EASS2015WorkLifeModuleCodebook.pdf#page=267) · [Context](https://cgss.ruc.edu.cn/info/1014/1015.htm) · [Terms](https://cssd.ruc.edu.cn/api/v1/hub/licenses/3/preview) · [Fees](https://cssd.ruc.edu.cn/terms_use) · [Supplement](https://cssd.ruc.edu.cn/guide)

**Dataset reference**<br>
Renmin University of China. Chinese General Social Survey (2015 · CSSD v2.0). https://cssd.ruc.edu.cn/dataset/70?versionNo=2.0

**Selected publication · Includes selected cycle**<br>
[Tracing the dynamics of intergenerational educational mobility in China](https://doi.org/10.1186/s40711-025-00243-1)<br>
*The Journal of Chinese Sociology* (2025) · DOI `10.1186/s40711-025-00243-1` · [Publication record](https://link.springer.com/article/10.1186/s40711-025-00243-1)

Seven CGSS waves including 2015. Check harmonisation across waves.

Document review 2026-12-20　 ·　 [Surveys](#cat-survey) · [Back to top](#directory)

---

<a id="ds-cfps"></a>

### CFPS · China Family Panel Studies

**How many years of education have respondents completed?**

2022 · China · Individual respondents · Longitudinal<br>
Unit of observation · Person

**Measurement**　`CFPS2022EDUY` · Field · Technical guide<br>
Individual file, section 3.2.4 of the 2022 guide. Derived years completed.

When attainment and attendance stages differ, the construction uses the larger of two estimates. The _IM variant uses hot-deck imputation. Check special values before averaging.

**Access**　Application · Fee unconfirmed<br>
Apply through the CFPS Data Center or PKU Open Data. A 2022 project notice describes free public data on application. Confirm current charges. The indexed agreement limits use to personal, non-commercial academic or policy research. Protect privacy, cite the project and notify it of publications. Do not redistribute data or send raw or derived datasets to external AI services.

> **Terms**　Only indexed text was available for this source. Confirm the current agreement with the provider.

[Coding and permitted uses](docs/china.md)

[Provider](https://www.isss.pku.edu.cn/cfps/en/data/public/index.htm) · [Measure](https://www.isss.pku.edu.cn/cfps/docs/20241102182535367192.pdf) · [Context](https://www.isss.pku.edu.cn/cfps/docs/20191120153635719411.pdf) · [Terms](https://www.isss.pku.edu.cn/cfps/sjzx/yhsyxy/7e0dd1025b004c0c8fb0188e19ae0e4f.htm) · [Fees](https://www.frontiersin.org/journals/nutrition/articles/10.3389/fnut.2026.1867171/full) · [Supplement](https://www.isss.pku.edu.cn/cfps/cjwt/fbxg/1379028.htm)

**Dataset reference**<br>
Peking University. China Family Panel Studies (2022). https://www.isss.pku.edu.cn/cfps/en/data/public/index.htm

**Selected publication · Includes selected cycle**<br>
[The Association Between Parental Homework Checking and Chinese Adolescents’ Loneliness: The Mediating Role of Academic Pressure and the Moderating Role of Parental Educational Expectations](https://doi.org/10.3390/bs16060860)<br>
*Behavioral Sciences* (2026) · DOI `10.3390/bs16060860` · [Publication record](https://www.mdpi.com/2076-328X/16/6/860)

Section 3.2.5 uses cfps2022eduy as a covariate. The analysis is cross-sectional within the 2022 wave.

Document review 2026-12-20　 ·　 [Longitudinal studies](#cat-panel) · [Back to top](#directory)

---

<a id="ds-ceps"></a>

### CEPS · China Education Panel Survey

**How far do ninth graders wish to study?**

2013/14 · CSSD v1.0 · G9 · China · Grade 9 baseline respondents · Longitudinal<br>
Unit of observation · Student

**Measurement**　`C22` · Questionnaire item · Questionnaire<br>
Grade 9 student form, section C, item 22

This measures a desired level of study. Do not assume it measures predicted attainment or that C22 is a released column. The next wave’s Grade 8 form uses B18.

**Access**　Registration · Free for non-commercial use<br>
Verify identity and follow the non-commercial licence. The online subset service is free. No onward sharing, public posting of substantive data, automated harvesting or AI training, validation or testing. Check cross-border permission, citation, deposit and deletion duties.

[Provider](https://cssd.ruc.edu.cn/dataset/144?versionNo=1.0) · [Measure](https://ceps.ruc.edu.cn/__local/E/3E/53/A79731C8960FF6CBE305DFCD9E4_AFFB258D_774B3.pdf?e=.pdf) · [Context](https://ceps.ruc.edu.cn/__local/B/D8/E0/9AF3AF02994CCA5B32D90019E6F_C13CF117_18387C.pdf?e=.pdf) · [Terms](https://cssd.ruc.edu.cn/api/v1/hub/licenses/3/preview) · [Fees](https://cssd.ruc.edu.cn/terms_use) · [Supplement](https://cssd.ruc.edu.cn/guide)

**Dataset reference**<br>
Renmin University of China. China Education Panel Survey (2013/14 · CSSD v1.0 · G9). https://cssd.ruc.edu.cn/dataset/144?versionNo=1.0

**Selected publication · Includes selected cycle**<br>
[Internal Migration: Understanding Parent-Child Differences in Educational Expectations](https://doi.org/10.1007/s11113-024-09863-w)<br>
*Population Research and Policy Review* (2024) · DOI `10.1007/s11113-024-09863-w` · [Publication record](https://pubmed.ncbi.nlm.nih.gov/40123763/)

CEPS baseline educational expectations of parents and children. Check grade-specific forms.

Document review 2026-12-20　 ·　 [Longitudinal studies](#cat-panel) · [Back to top](#directory)

---

<a id="ds-charls"></a>

### CHARLS · China Health and Retirement Longitudinal Study

**How does education vary among older adults?**

2011 · Baseline · China · Target adults aged 45+ and spouses · Longitudinal<br>
Unit of observation · Person

**Measurement**　`BD001` · Questionnaire item · Questionnaire<br>
Household questionnaire, demographic background, BD001

BD001 concerns the respondent. BF004 concerns the spouse. Register and request this wave.

**Access**　Application · Fee unconfirmed<br>
Sign the user agreement, verify identity and request each wave. Redistribution permission is unconfirmed.

[Provider](https://charls.pku.edu.cn/sj/a2011nqgjxdc.htm) · [Measure](https://charls.pku.edu.cn/wenjian/jixianjiahuwenjuan.pdf) · [Context / Supplement](https://charls.pku.edu.cn/) · [Terms / Fees](https://charls.pku.edu.cn/Faq/cjwt.htm)

**Dataset reference**<br>
Peking University. China Health and Retirement Longitudinal Study (2011 · Baseline). https://charls.pku.edu.cn/sj/a2011nqgjxdc.htm

**Selected publication · Design or methods**<br>
[Cohort profile: the China Health and Retirement Longitudinal Study (CHARLS)](https://doi.org/10.1093/ije/dys203)<br>
*International Journal of Epidemiology* (2014) · DOI `10.1093/ije/dys203` · [Publication record](https://pubmed.ncbi.nlm.nih.gov/23243115/)

Cohort profile describes the 2011–12 baseline.

Document review 2026-12-20　 ·　 [Longitudinal studies](#cat-panel) · [Back to top](#directory)

---

<a id="ds-clhls"></a>

### CLHLS · Chinese Longitudinal Healthy Longevity Survey

**How is education related to later-life functioning?**

1998–2018 · V2 · 2008/09 · China · Older respondents aged 65+ · Longitudinal<br>
Unit of observation · Person

**Measurement**　`Years of schooling` · Construct · Secondary account<br>
2008 baseline in the paper, Methods, Education. Raw longitudinal variable name unconfirmed.

The paper groups years as 0, 1–6 and 7 or more. These are analytical categories. The linked 2008 codebook belongs to a separate cross-sectional release.

**Access**　Application · Historically free<br>
The indexed WBO7LK V2 record directs applicants to sign in and apply to the CLHLS group for restricted files. Its CC0 field does not establish permission to redistribute restricted records. Check the agreement and charges for the chosen file. Historical free access and the 2008 cross-section do not settle these questions.

> **Terms**　Only indexed text was available for this source. Confirm the current agreement with the provider.

[Coding and permitted uses](docs/china.md)

[Provider](https://opendata.pku.edu.cn/file.xhtml?fileId=10357) · [Measure](https://link.springer.com/article/10.1186/s12877-018-0785-4) · [Context](https://opendata.pku.edu.cn/dataset.xhtml?persistentId=doi%3A10.18170%2FDVN%2FZ6TVA0) · [Terms](https://opendata.pku.edu.cn/dataset.xhtml?persistentId=doi%3A10.18170%2FDVN%2FWBO7LK&version=2.0) · [Fees](https://pmc.ncbi.nlm.nih.gov/articles/PMC3893304/) · [Supplement](https://opendata.pku.edu.cn/file.xhtml?fileId=292&version=1.1)

**Dataset reference**<br>
Peking University. Chinese Longitudinal Healthy Longevity Survey (1998–2018 · V2 · 2008/09). DOI 10.18170/DVN/WBO7LK. https://opendata.pku.edu.cn/file.xhtml?fileId=10357

**Selected publication · Includes selected cycle**<br>
[The relationship and mechanism between education and functional health status transition among older persons in China](https://doi.org/10.1186/s12877-018-0785-4)<br>
*BMC Geriatrics* (2018) · DOI `10.1186/s12877-018-0785-4` · [Publication record](https://pmc.ncbi.nlm.nih.gov/articles/PMC5896027/)

Education and later-life functioning, including the 2008 survey.

Document review 2026-12-20　 ·　 [Longitudinal studies](#cat-panel) · [Back to top](#directory)

---

<a id="ds-mcs"></a>

### MCS · Millennium Cohort Study

**How happy are adolescents with their schoolwork?**

2015–16 · Sweep 6 · SN 8156 · United Kingdom · Cohort members around age 14 · Longitudinal<br>
Unit of observation · Person

**Measurement**　`SCWK` · Questionnaire item · Questionnaire<br>
Young Person Questionnaire, SCWK

The scale runs from 1 for happiest to 7 for least happy. SCHL concerns the school itself.

**Access**　Registration · Free for non-commercial use<br>
Register and check the UKDS End User Licence for the main file. Linked products can require additional approval.

[Provider](https://cls.ucl.ac.uk/cls-studies/millennium-cohort-study/mcs-age-14-sweep/) · [Measure](https://cls.ucl.ac.uk/wp-content/uploads/2017/12/MCS6-Young-Person-Questionnaire.pdf) · [Context / Supplement](https://doc.ukdataservice.ac.uk/doc/8156/mrdoc/pdf/mcs6_user_guide_ed2_2020-08-10.pdf) · [Terms](https://ukdataservice.ac.uk/find-data/access-conditions/safeguarded-access/) · [Fees](https://ukdataservice.ac.uk/help/access-policy/frequently-asked-questions-faqs-about-how-to-get-data-and-our-access-policy/)

**Dataset reference**<br>
UCL Centre for Longitudinal Studies. Millennium Cohort Study (2015–16 · Sweep 6 · SN 8156). https://cls.ucl.ac.uk/cls-studies/millennium-cohort-study/mcs-age-14-sweep/

**Selected publication · Includes selected cycle**<br>
[Social Media Use and Adolescent Mental Health: Findings From the UK Millennium Cohort Study](https://doi.org/10.1016/j.eclinm.2018.12.005)<br>
*EClinicalMedicine* (2018) · DOI `10.1016/j.eclinm.2018.12.005` · [Publication record](https://pmc.ncbi.nlm.nih.gov/articles/PMC6537508/)

Age 14 sweep, social media and mental health. SCWK is a separate example.

Document review 2026-12-20　 ·　 [Longitudinal studies](#cat-panel) · [Back to top](#directory)

---

<a id="ds-nlsy97"></a>

### NLSY97 · National Longitudinal Survey of Youth 1997

**What grade had respondents completed by the latest interview?**

1997–2021 · R1–20 · United States · Birth cohorts 1980–84 · Longitudinal<br>
Unit of observation · Person

**Measurement**　`CVC_HGC_EVER` · Field · Technical guide<br>
Appendix 1, education variable creation

The last interview date varies between respondents. Select the intended release in NLS Investigator.

**Access**　Provider portal · Free<br>
NLS Investigator provides public files at no cost. Browsing needs no account. Saving sets online requires one. Check separate restricted-file rules. Redistribution rights unconfirmed.

[Provider / Terms / Fees](https://www.nlsinfo.org/content/getting-started/accessing-data) · [Measure](https://www.nlsinfo.org/content/cohorts/nlsy97/other-documentation/codebook-supplement/appendix-1-education-variable) · [Context](https://www.bls.gov/nls/notices/2024/nlsy97-data-release-20.htm) · [Supplement](https://www.bls.gov/nls/cohorts.htm)

**Dataset reference**<br>
US Bureau of Labor Statistics. National Longitudinal Survey of Youth 1997 (1997–2021 · R1–20). https://www.nlsinfo.org/content/getting-started/accessing-data

**Selected publication · Different sample or release**<br>
[Understanding links between adolescent health and educational attainment](https://doi.org/10.1353/dem.0.0078)<br>
*Demography* (2009) · DOI `10.1353/dem.0.0078` · [Publication record](https://pmc.ncbi.nlm.nih.gov/articles/PMC2831357/)

Uses the 1997–2003 period, not the full 20-round release.

Document review 2026-12-20　 ·　 [Longitudinal studies](#cat-panel) · [Back to top](#directory)

---

<a id="ds-ipeds"></a>

### IPEDS · Integrated Postsecondary Education Data System

**How does enrolment vary by study level and attendance status?**

Fall 2023 · Final · United States · Reporting postsecondary institutions · Repeated cross-section<br>
Unit of observation · Institution × enrolment group

**Measurement**　`EFALEVEL` · Field · Indicator or table definition<br>
Fall enrolment table, record key UNITID × EFALEVEL

EFALEVEL identifies a group. It is not a count. Pair it with the appropriate enrolment column and avoid overlapping totals.

**Access**　Direct download · Fee not stated<br>
The federal record marks this product public and lists CC0 1.0. Do not extrapolate the licence to every file in the multi-product archive.

[Provider / Measure / Terms / Fees](https://catalog.data.gov/dataset/ipeds-fall-enrollment-race-ethnicity-gender-attendance-status-and-level-of-student-fa-2023) · [Context / Supplement](https://nces.ed.gov/ipeds)

**Dataset reference**<br>
NCES. Integrated Postsecondary Education Data System (Fall 2023 · Final). https://catalog.data.gov/dataset/ipeds-fall-enrollment-race-ethnicity-gender-attendance-status-and-level-of-student-fa-2023

**Selected publication · Different sample or release**<br>
[Measuring Geographic Opportunity for Higher Education in US Metropolitan Areas](https://doi.org/10.1057/s41307-024-00381-0)<br>
*Higher Education Policy* (2024) · DOI `10.1057/s41307-024-00381-0` · [Publication record](https://link.springer.com/article/10.1057/s41307-024-00381-0)

Uses 2018/19 IPEDS. The selected table is Fall 2023.

Document review 2026-12-20　 ·　 [Administrative data](#cat-admin) · [Back to top](#directory)

---

<a id="ds-ccd"></a>

### CCD · Common Core of Data

**How large are public schools?**

2022/23 · v1a · United States · Public elementary and secondary schools · Repeated cross-section<br>
Unit of observation · School × membership group

**Measurement**　`Student membership` · Published indicator · Indicator or table definition<br>
IES v1a, student membership by grade, race/ethnicity and sex

Use the membership product with the corresponding directory year. Distinguish suppressed cells from zeros.

**Access**　Direct download · Fee not stated<br>
IES identifies this release as public-use and unweighted. No file-specific redistribution licence was confirmed.

[Provider / Measure / Terms / Fees](https://ies.ed.gov/use-work/dataset/2022-23-common-core-data-ccd-universe-files-version-1a?pubid=2024151) · [Context](https://nces.ed.gov/ccd/quickfacts.asp) · [Supplement](https://nces.ed.gov/ccd/files.asp)

**Dataset reference**<br>
NCES. Common Core of Data (2022/23 · v1a). https://ies.ed.gov/use-work/dataset/2022-23-common-core-data-ccd-universe-files-version-1a?pubid=2024151

**Selected publication · Different sample or release**<br>
[School desegregation by redrawing district boundaries](https://doi.org/10.1038/s41598-024-71578-x)<br>
*Scientific Reports* (2024) · DOI `10.1038/s41598-024-71578-x` · [Publication record](https://www.nature.com/articles/s41598-024-71578-x)

The paper uses 2021/22 CCD, one year before the selected release.

Document review 2026-12-20　 ·　 [Administrative data](#cat-admin) · [Back to top](#directory)

---

<a id="ds-dfe-spc"></a>

### DfE-SPC · Schools, pupils and their characteristics

**How does eligibility for free meals vary across regions?**

2023/24 · England · Pupils included in the school census · Repeated cross-section<br>
Unit of observation · Region × year

**Measurement**　`FSM eligibility by region` · Published indicator · Indicator or table definition<br>
Regional FSM eligibility table, select 2023/24

Eligibility differs from take-up. These are regional aggregates and cover England only.

**Access**　Direct download · Fee not stated<br>
Open Government Licence. Acknowledge the source and check exclusions.

[Provider / Measure / Terms / Fees](https://explore-education-statistics.service.gov.uk/find-statistics/school-pupils-and-their-characteristics/2023-24/explore) · [Context](https://explore-education-statistics.service.gov.uk/find-statistics/school-pupils-and-their-characteristics/2023-24) · [Supplement](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/)

**Dataset reference**<br>
Department for Education. Schools, pupils and their characteristics (2023/24). https://explore-education-statistics.service.gov.uk/find-statistics/school-pupils-and-their-characteristics/2023-24/explore

**Selected publication · Related data product**<br>
[Data Resource: the National Pupil Database (NPD)](https://ijpds.org/index.php/ijpds/article/view/1101)<br>
*International Journal of Population Data Science* (2019) · DOI `10.23889/ijpds.v4i1.1101`

Describes the underlying school census in the National Pupil Database. The selected regional table is a different product.

Document review 2026-12-20　 ·　 [Administrative data](#cat-admin) · [Back to top](#directory)

---

<a id="ds-stars"></a>

### STARS · Strengthening Teachers Accountability to Reach All Students

**How do mathematics scores differ between study arms?**

2019 · Endline v01 · Ghana · Pupils in sampled primary schools · Randomised trial<br>
Unit of observation · Student

**Measurement**　`maths_h_score` · Field · Variable dictionary<br>
student_data.dta, section H

This is a section score. Check circuit-level allocation and school-level contrasts before estimating effects.

**Access**　Provider portal · Fee unconfirmed<br>
Public-use release. Follow the study citation requirements and check the download terms. No blanket reuse licence confirmed.

[Provider / Context / Terms / Fees / Supplement](https://microdata.worldbank.org/catalog/5943) · [Measure](https://microdata.worldbank.org/catalog/5943/variable/F6/V1850?name=maths_h_score)

**Dataset reference**<br>
A. Fitzpatrick, A. Lucas & S. Beg. Strengthening Teachers Accountability to Reach All Students (2019 · Endline v01). DOI 10.48529/nag7-bn13. https://microdata.worldbank.org/catalog/5943

**Selected publication · Design or methods**<br>
[Facilitating real-time cost collection and evaluating cost-effectiveness in a multi-armed study with government partners in Ghana](https://doi.org/10.1080/19439342.2021.2024589)<br>
*Journal of Development Effectiveness* (2023) · DOI `10.1080/19439342.2021.2024589` · [Publication record](https://poverty-action.org/sites/default/files/2024-07/Facilitating%20real-time%20cost%20collection%20and%20evaluating%20cost-effectiveness%20in%20a%20multi-armed%20study%20with%20government%20partners%20in%20Ghana%20%281%29.pdf)

Cost analysis of STARS in Ghana. This does not identify the section H outcome.

Document review 2026-12-20　 ·　 [Intervention trials](#cat-trial) · [Back to top](#directory)

---

<a id="ds-egrs-ii"></a>

### EGRS-II · Early Grade Reading Study II

**How did reading fluency vary by intervention arm?**

2019 · Wave 4 · v01 · South Africa, Mpumalanga · Grade 3 cohort in a 180-school trial · Randomised trial<br>
Unit of observation · Student

**Measurement**　`English oral reading fluency` · Construct · Data documentation<br>
Survey instrument, learner assessment

Check the assessment language, cohort and school-level assignment. Request a non-commercial licence.

**Access**　Application · Fee unconfirmed<br>
Licensed files for non-commercial use only. Apply under the archive conditions.

[Provider / Measure / Terms / Fees](https://microdata.worldbank.org/catalog/3863) · [Context / Supplement](https://microdata.worldbank.org/catalog/3863/related-materials)

**Dataset reference**<br>
Department of Basic Education and University of the Witwatersrand (2020). Early Grade Reading Study 2019, Wave 4. Version 1. DataFirst. DOI 10.25828/h109-3y92. https://microdata.worldbank.org/catalog/3863

**Selected publication · Includes selected cycle**<br>
[Can virtual replace in-person coaching? Experimental evidence on teacher professional development and student learning](https://doi.org/10.1016/j.jdeveco.2021.102815)<br>
*Journal of Development Economics* (2022) · DOI `10.1016/j.jdeveco.2021.102815` · [Publication record](https://www.sciencedirect.com/science/article/pii/S0304387821001668)

South African coaching experiment through Grade 3 in 2019.

Document review 2026-12-20　 ·　 [Intervention trials](#cat-trial) · [Back to top](#directory)

---

<a id="ds-sihr"></a>

### SIHR · Schooling, Income, and Health Risk

**How far did participants progress after cash transfers?**

2012 · Round 4 · v02 · Malawi, Zomba · Core female respondents followed from baseline · Randomised trial<br>
Unit of observation · Person

**Measurement**　`s7q07a` · Field · Variable dictionary<br>
SIHR4_PII_S7A_public.dta, Section 7A

Check category codes and companion fields before converting to years. Link assignment and examine attrition.

**Access**　Provider portal · Fee unconfirmed<br>
Public-use release. Follow the study citation requirements and check the download terms. No blanket reuse licence confirmed.

[Provider / Terms / Fees](https://microdata.worldbank.org/index.php/catalog/3778) · [Measure](https://microdata.worldbank.org/catalog/3778/variable/F18/V634?name=s7q07a) · [Context / Supplement](https://microdata.worldbank.org/catalog/3778/data-dictionary/F18)

**Dataset reference**<br>
B. Özler, S. Baird, C. McIntosh & E. Chirwa. Schooling, Income, and Health Risk (2012 · Round 4 · v02). DOI 10.48529/pqf5-2594. https://microdata.worldbank.org/index.php/catalog/3778

**Selected publication · Design or methods**<br>
[When the money runs out: Do cash transfers have sustained effects on human capital accumulation?](https://doi.org/10.1016/j.jdeveco.2019.04.004)<br>
*Journal of Development Economics* (2019) · DOI `10.1016/j.jdeveco.2019.04.004` · [Publication record](https://hsrc.himmelfarb.gwu.edu/sphhs_global_facpubs/355/)

Follow-up of the Malawi cash-transfer experiment. No claim of the same file revision.

Document review 2026-12-20　 ·　 [Intervention trials](#cat-trial) · [Back to top](#directory)

---

<a id="ds-oulad"></a>

### OULAD · Open University Learning Analytics Dataset

**How often did students interact with a resource each day?**

UCI 349 · 2015 · United Kingdom · Students in seven modules · Activity log<br>
Unit of observation · Student × module presentation × resource × day

**Measurement**　`sum_click` · Field · Data documentation<br>
studentVle.csv, Data Records

Clicks cannot establish attention or time on task. Retain module and presentation keys.

**Access**　Direct download · Free<br>
CC BY 4.0. Credit the source, link the licence and indicate changes.

[Provider / Context / Terms / Supplement](https://archive.ics.uci.edu/dataset/349/open%2Buniversity%2Blearning%2Banalytics%2Bdataset) · [Measure / Fees](https://pmc.ncbi.nlm.nih.gov/articles/PMC5704676/)

**Dataset reference**<br>
The Open University / UCI. Open University Learning Analytics Dataset (UCI 349 · 2015). DOI 10.24432/C5KK69. https://archive.ics.uci.edu/dataset/349/open%2Buniversity%2Blearning%2Banalytics%2Bdataset

**Selected publication · Design or methods**<br>
[Open University Learning Analytics dataset](https://doi.org/10.1038/sdata.2017.171)<br>
*Scientific Data* (2017) · DOI `10.1038/sdata.2017.171` · [Publication record](https://pmc.ncbi.nlm.nih.gov/articles/PMC5704676/)

OULAD data descriptor and studentVle table documentation.

Document review 2026-12-20　 ·　 [Learning analytics](#cat-log) · [Back to top](#directory)

---

<a id="ds-ednet"></a>

### EdNet · EdNet student interaction dataset

**How does response time vary across questions?**

KT1 · Santa platform, Korea · Language test preparation users · Activity log<br>
Unit of observation · Learner × answer event

**Measurement**　`elapsed_time` · Field · Data documentation<br>
KT1 column definitions, milliseconds

Timestamps are shifted. Record the downloaded archive version. Research use is non-commercial.

**Access**　Direct download · Fee not stated<br>
CC BY-NC 4.0. Attribute the source and limit reuse to non-commercial purposes.

[Provider / Measure / Context / Terms / Fees / Supplement](https://github.com/riiid/ednet)

**Dataset reference**<br>
Riiid. EdNet student interaction dataset (KT1). https://github.com/riiid/ednet

**Selected publication · Design or methods**<br>
[EdNet: A Large-Scale Hierarchical Dataset in Education](https://link.springer.com/chapter/10.1007/978-3-030-52240-7_13)<br>
*Artificial Intelligence in Education · AIED* (2020) · DOI `10.1007/978-3-030-52240-7_13`

Conference paper describing EdNet. Check the KT1 subset separately.

Document review 2026-12-20　 ·　 [Learning analytics](#cat-log) · [Back to top](#directory)

---

<a id="ds-assistments"></a>

### ASSISTments · ASSISTments Skill Builder

**How often do learners answer correctly without help on the first attempt?**

2009/10 · Skill Builder · ASSISTments platform · Students using mastery practice · Activity log<br>
Unit of observation · Learner × problem record

**Measurement**　`correct` · Field · Data documentation<br>
Data description, correct

Requests for help can be coded zero. Check duplicate problem rows and the selected file variant.

**Access**　Provider portal · Fee not stated<br>
No specific redistribution licence confirmed for this product. Use the provider link and check terms before reuse.

[Provider / Context / Terms / Fees / Supplement](https://sites.google.com/site/assistmentsdata/home/2009-2010-assistment-data/skill-builder-data-2009-2010) · [Measure](https://sites.google.com/site/assistmentsdata/home/2009-2010-assistment-data)

**Dataset reference**<br>
ASSISTments research team. ASSISTments Skill Builder (2009/10 · Skill Builder). https://sites.google.com/site/assistmentsdata/home/2009-2010-assistment-data/skill-builder-data-2009-2010

**Selected publication · Includes selected cycle**<br>
[Deep knowledge tracing with learning curves](https://doi.org/10.3389/fpsyg.2023.1150329)<br>
*Frontiers in Psychology* (2023) · DOI `10.3389/fpsyg.2023.1150329` · [Publication record](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2023.1150329/full)

Explicitly uses the 2009/10 Skill Builder subset alongside other datasets.

Document review 2026-12-20　 ·　 [Learning analytics](#cat-log) · [Back to top](#directory)

---

<a id="ds-epm"></a>

### EPM · Educational Process Mining

**How do students move between exercises during a session?**

UCI 346 · 2015 · Italy · First-year engineering students · Activity log<br>
Unit of observation · Student × session × activity

**Measurement**　`exercise` · Field · Data documentation<br>
Processes, exercises_info.txt and features_info.txt

Processed activity records differ from raw logs. Order events within learner and session.

**Access**　Direct download · Fee not stated<br>
CC BY 4.0. Credit the source, link the licence and indicate changes.

[Provider / Measure / Context / Terms / Fees / Supplement](https://archive.ics.uci.edu/dataset/346/educational%2Bprocess%2Bmining%2Bepm%2Ba%2Blearning%2Banalytics%2Bdata%2Bset)

**Dataset reference**<br>
University of Genoa / UCI. Educational Process Mining (UCI 346 · 2015). https://doi.org/10.24432/C5NP5K

**Selected publication · Related data product**<br>
[A learning analytics approach to correlate the academic achievements of students with interaction data from an educational simulator](https://doi.org/10.1007/978-3-319-24258-3_26)<br>
*Design for Teaching and Learning in a Networked World · EC-TEL* (2015) · DOI `10.1007/978-3-319-24258-3_26` · [Publication record](https://research.tue.nl/p/en/research-outputs/a-learning-analytics-approach-to-correlate-the-academic-achieveme)

Conference paper on the Genoa simulator study. Identity with every UCI 346 file is unconfirmed.

Document review 2026-12-20　 ·　 [Learning analytics](#cat-log) · [Back to top](#directory)

---

<a id="ds-wdi"></a>

### WDI · World Development Indicators

**How has secondary enrolment changed over time?**

SE.SEC.ENRR · 1970–2025 · Global · All secondary enrolments relative to the official age population · Time series<br>
Unit of observation · Economy × year

**Measurement**　`SE.SEC.ENRR` · Published indicator · Indicator or table definition<br>
DataBank metadata, SE.SEC.ENRR

The numerator includes learners outside the intended age range. Values may exceed 100%. Coverage varies.

**Access**　Direct download · Free<br>
CC BY 4.0. Credit the source, link the licence and indicate changes.

[Provider / Context / Terms / Supplement](https://data.worldbank.org/indicator/SE.SEC.ENRR) · [Measure](https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SE.SEC.ENRR) · [Fees](https://data.worldbank.org/)

**Dataset reference**<br>
World Bank / UNESCO UIS. World Development Indicators (SE.SEC.ENRR · 1970–2025). https://data.worldbank.org/indicator/SE.SEC.ENRR

**Selected publication · Same series**<br>
[COVID-19 school closures, learning losses and intergenerational mobility](https://doi.org/10.1057/s41599-026-06967-w)<br>
*Humanities and Social Sciences Communications* (2026) · DOI `10.1057/s41599-026-06967-w` · [Publication record](https://www.nature.com/articles/s41599-026-06967-w)

The secondary gross enrolment figure cites WDI. Export vintage may differ.

Document review 2026-12-20　 ·　 [Indicators](#cat-indicator) · [Back to top](#directory)

---

<a id="ds-uis"></a>

### UIS · UNESCO Institute for Statistics Education Data

**How do completion rates compare across levels of education?**

SDG 4.1.2 · 2026-11 bulk · Global · People 3–5 years above the intended age for the final grade · Time series<br>
Unit of observation · Country × level × year

**Measurement**　`SDG 4.1.2` · Published indicator · Indicator or table definition<br>
Education browser, indicator 4.1.2 and level

Separate modelled estimates from observed values. Record the export date and release as this is a live series.

**Access**　Direct download · Free<br>
UIS permits sharing without charge by default under CC BY-SA 4.0. Give the full source URL and extraction date. Check exceptions before reuse.

[Provider](https://databrowser.uis.unesco.org/resources/bulk) · [Measure](https://www.uis.unesco.org/sites/default/files/medias/fichiers/2025/07/Metadata-4.1.2.pdf) · [Context](https://databrowser.uis.unesco.org/about) · [Terms / Fees](https://databrowser.uis.unesco.org/terms-and-conditions) · [Supplement](https://databrowser.uis.unesco.org/)

**Dataset reference**<br>
UNESCO Institute for Statistics. UNESCO Institute for Statistics Education Data (SDG 4.1.2 · 2026-11 bulk). https://databrowser.uis.unesco.org/resources/bulk

**Selected publication · Design or methods**<br>
[A Bayesian model for estimating Sustainable Development Goal indicator 4.1.2: School completion rates](https://doi.org/10.1111/rssc.12595)<br>
*Journal of the Royal Statistical Society Series C* (2022) · DOI `10.1111/rssc.12595` · [Publication record](https://tcg.uis.unesco.org/wp-content/uploads/sites/4/2022/11/WG_HHS_3_Completion-rate-model-JRSS-C.pdf)

Estimation method for SDG 4.1.2. It predates the current release.

Document review 2026-12-20　 ·　 [Indicators](#cat-indicator) · [Back to top](#directory)

---

<a id="ds-hdro"></a>

### HDRO · Human Development Report composite indices and components

**How does adult schooling vary between countries?**

HDR 2025 · 1990–2023 · Global · Adults aged 25 and older · Time series<br>
Unit of observation · Economy × year

**Measurement**　`Mean years of schooling` · Published indicator · Technical guide<br>
All composite indices and components, HDI education dimension

Distinguish attained schooling from expected schooling. Use one release for trend comparisons.

**Access**　Direct download · Fee not stated<br>
HDR site terms specify CC BY 3.0 IGO. Credit the source and check underlying third-party data.

[Provider / Fees](https://hdr.undp.org/data-center/documentation-and-downloads) · [Measure](https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Technical_Notes.pdf) · [Context / Supplement](https://hdr.undp.org/sites/default/files/publications/additional-files/2023-06/ahdr-2022-full-report.pdf) · [Terms](https://hdr.undp.org/terms-use)

**Dataset reference**<br>
UNDP Human Development Report Office. Human Development Report composite indices and components (HDR 2025 · 1990–2023). https://hdr.undp.org/data-center/documentation-and-downloads

**Selected publication · Different sample or release**<br>
[The Subnational Human Development Database](https://doi.org/10.1038/sdata.2019.38)<br>
*Scientific Data* (2019) · DOI `10.1038/sdata.2019.38` · [Publication record](https://pubmed.ncbi.nlm.nih.gov/30860498/)

Subnational database derived in part from earlier HDRO data. The 2025 release is newer.

Document review 2026-12-20　 ·　 [Indicators](#cat-indicator) · [Back to top](#directory)

---

## Sources and reuse

Cite the provider, release and files you used. Cite the example paper only when you discuss that study. The [MIT licence](LICENSE) covers original repository material. [Third-party terms and brand exclusions](NOTICE.md) apply.

[Contribute](CONTRIBUTING.md) · [Changelog](CHANGELOG.md) · [Evidence and limitations](docs/evidence.md) · [Back to top](#directory)
