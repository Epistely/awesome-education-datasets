# 维护手册 · 单人维护版

## 触发与分工

|周期|机器任务|编辑决策|
|---|---|---|
|每个 PR 与 main 推送|校验字段、日期、重复键、主页同步，运行测试|核查来源与申请条件，检查差异后合并|
|每周一 02:23 UTC，上海 10:23|在默认分支运行链接检查，列出到期条目|查 Actions 失败记录，复看迁移和访问限制，必要时开修复 PR|
|每月首周|人工查看运行历史、积压、上游新版本和依赖更新|检查至少一条无报错的记录，防范页面内容已变但仍返回 200|
|距上次核查满 90 天|周检提示到期|重查入口、变量、使用条件与两种语言，记录依据后更新日期|
|每季度|汇总变更和未解问题|检查分类冲突、撤回、许可证、域名白名单及 Actions 固定版本|

工作流假定默认分支为 main。启用前先确认 Actions 权限、运行额度及计费设置。只使用 contents: read，不注入密钥，不自动合并，不自动改审核日期。目录检查使用 Python 3.10+、PyYAML 和 jsonschema，离线搜索测试使用 Node.js 20+ 标准库。checkout 固定提交，更新时对照 [发布记录](https://github.com/actions/checkout/releases)。参考 [令牌权限](https://docs.github.com/en/actions/tutorials/authenticate-with-github_token) 及 [停用规则](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows)。公开仓库 60 天无活动可能停用计划任务，每月手动检查。定时执行可能延迟，不承诺准点。

## 报错处置

- 本地执行 CONTRIBUTING 中的命令。校验器支持本项目 schema 所用规则，新加 schema 关键字时同步更新校验器和测试。编辑脚本或 schema 需逐行看差异。
- 定时任务及 main 手动触发会对六类数据源作基础监测。仅对审核过的域名发 HEAD，不跟跳转、不登录、不抓取数据。新增域名需复核所有权后加入 scripts/hosts.json。运行 python3 scripts/monitor.py 可在有网络的环境手动检查。
- 2xx 只说明服务器响应。3xx 核对最终机构和新路径。401、403、405、429 用普通浏览器复查，尊重访问限制。404、410 先查官方迁移公告。超时与 5xx 次日再试。所有异常或到期使监测返回非零，查看日志区分，不能自动删除条目。
- 两次复查仍无法访问则标 stale，在 PR 写明日期、影响与替代入口。修复后重跑。若上一版生成错误，用还原 PR 恢复上一已验证版本并重新生成两页。
- 上线前在 GitHub 手动跑一次并核对运行时间。当前顺序请求总超时上限受 25 分钟任务限制，大规模扩展前按域名分批、限速并分日调度，监控遗漏。禁止为消除警报而批量刷新日期。

## 发布检查

确认没有参与者数据、访问令牌、第三方原文或受限材料。确认原创文本与代码授权方案，分别记录，第三方数据遵循原许可。先在 PR 预览双语跳转，再手动触发主分支周检。新增项目为次版本，修订链接为补丁，不兼容结构变更为主版本。维护日志记录新增、修正、撤下、未决限制与回滚版本。实际启用情况以仓库 Actions 记录为准。

## 目录回归与监测

CSSD 仅人工查阅。监测器应在发起请求前返回 manual-policy。基础监测覆盖六类数据源。完整检查另含论文、DOI 和文档。离线演练不证明网址可用。每季度优先核查 source_limits 非 none、secondary、historical 与 unconfirmed。检查 375、768 像素及桌面浏览器两种语言，核对展开卡片、组合筛选、零结果和重置。禁止将表单元素命名为 reset 或 submit。

Review CSSD manually. The monitor covers six dataset source roles. Review publication records separately. Check both languages, long labels and reset behaviour in a real browser after template changes.

## 外链核对 / External references

推送至 main、在 main 手动运行工作流或提交同仓库 PR 时，destinations 任务执行以下检查。来自分叉仓库的 PR 仅作离线回归。

1. `python3 scripts/links.py` 打印按网址排序的清单。从 0 开始编号，同一文件的页码片段合并。保留版本查询参数。
2. `python3 scripts/online.py` 只访问已核对的 HTTPS 主机，按主机限速。最多请求七跳，每个 HTML 或 PDF 响应最多读前 32 KiB，不记录正文、不登录、不解析受限数据。身份服务跳转、验证页、非 HTTPS 及未批准主机停止跟随。CSSD 地址单独人工核对。
3. `python3 scripts/publications.py` 向 Crossref 核对论文 DOI 和题名。比对忽略大小写、标点和排版，保留词序，不以模糊相似度判定通过。服务异常或题名差异交编辑复核。

工作流成功只代表任务执行完毕。查看 LINK 行的序号、结果、状态码链以及 PAPER 行的匹配结果。404 或 410 先查迁移。身份跳转、访问限制和超时不宜直接删除。记录核查日期、证据类型与剩余限制，保留历史链接变更的提交记录。

The main-branch audit checks HTTPS destinations and separately compares DOI and title metadata. Match each zero-based LINK index to the sorted inventory at the same commit. A successful job can contain unresolved warnings. Never treat a redirect, a DOI match or an HTTP response as proof of download rights.

[核查依据与限制 / Evidence and limitations](evidence.md)

Run `python3 scripts/history.py --strict` in a full clone before changing visibility. The push job checks reachable commits, tags, file names and distinct file contents. It logs categories and counts only. Check any warning privately. Pattern checks cannot rule out every secret or personal detail. They do not inspect deleted remote refs, server settings, comments, logs or attachments.

调整可见性前在完整克隆中运行严格历史检查。严格模式发现需要复核的邮箱或文件时返回非零状态。主分支推送任务扫描可达提交、标签、文件名和去重文件内容，仅输出类型与计数。警告应在私有环境复核。规则匹配存在漏检可能，已删除的远端引用、服务端设置、评论、日志和附件须另查。
