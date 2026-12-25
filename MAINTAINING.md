# 维护与更新

日常使用请看[使用指南](README.md)。本版本从公开仓库 [wqliceman/thinking-tools-100](https://github.com/wqliceman/thinking-tools-100) 更新。GitHub 上的 `main` 用来保存已确认的改动。下文的更新命令适用于 Git 克隆的工作副本。ZIP 用户通过发行页更新。不会自动合并其他作者的修改，也不做后台定时更新。

## 平时怎么维护

最简单的做法是在 Codex 提出明确任务，例如下面这两句任选一句。

```text
请检查我的 wqliceman/thinking-tools-100 有没有比本机更新的提交。先看差异和检查结果。
确认工作区干净、可以快进后再更新并验证 Codex 能加载。若有本地修改，保留修改并告知差异。
```

```text
我用 $thinking-tools-100 时遇到这个问题【脱敏后的提问、回答、哪里不好】。
请在本地工作副本中用虚构示例复现，修改对应工具或入口，补一条复测场景。
验证后在本地提交。向公开仓库推送前，检查并去掉私人对话、身份信息和业务数据。
```

## 从自己的 GitHub 更新本机

在 PowerShell 运行下面这条命令。需要 Python 3.10 或更高版本和 Git。

```powershell
python -X utf8 "$HOME\.agents\skills\thinking-tools-100\maintain.py" --update
```

脚本只接受该仓库的 HTTPS 地址和 main 分支。它先检查本机是否有未提交文件，再拉取远端历史，在内存中检查待更新版本的工具目录，通过后才会快进到刚才检查的提交。遇到本地独立提交、未提交改动、校验失败时会停止。不会强制覆盖本地文件。结构校验不能代替内容评审，建议在新对话复测。

## 自己修改、提交并推送

进入本机的 Git 工作副本。先更新，再修改卡片或入口。在 PowerShell 里检查改动。下面以只改了风险与行动工具为例，其他文件请按实际名称选择。

```powershell
Set-Location "$HOME\.agents\skills\thinking-tools-100"
git status --short --branch
git diff
python -X utf8 maintain.py
```

确认校验与试用都通过后再提交。向公开仓库推送需要写权限，推送前确认所有改动都适合公开。以下最后一行才会把本地提交同步到 GitHub。如果只想留在本机，先省略最后一行。下次同步前先处理尚未推送的提交。

```powershell
git add -- references/risk.md
git diff --cached
git commit -m "docs(risk): 补充试点退出条件"
git push origin main
```

在新电脑上安装时，直接克隆到一个尚不存在的技能目录。下载公开版本无需仓库写权限。

```powershell
git clone https://github.com/wqliceman/thinking-tools-100.git "$HOME\.agents\skills\thinking-tools-100"
```

如需撤回已经推送的一次修改，在干净的 main 上用 `git revert <提交号>` 新增撤回提交，通过检查再推送，保留历史。

## 如何改一条工具

- 改提问匹配与工作方式，编辑 [SKILL.md](SKILL.md)。改 Codex 显示名和起始提示，编辑 [agents/openai.yaml](agents/openai.yaml)。
- 修改工具时在 [references](references) 下按编号或名称查找，保留编号。每行依次写编号、工具、触发场景、验证办法、容易误判的情况。按实际用途分组，编号沿用下方对照版本，和文件顺序无关。
- 改完先执行 `python -X utf8 maintain.py`。本机也可运行 `python -X utf8 "$HOME\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`。检查差异，只提交预期文件，再用 `git push origin main` 更新自己的仓库。
- 本地校验脚本检查调用名、文件链接、编号覆盖、重名和缺失字段。结构检查无法证明判断质量。入口规则改变时，用下表复测，记录哪些结论受到影响。

## 构建发行包

先拉取远端分支和标签，在 `SKILL.md` 的 `metadata.version` 中填写未占用的三段式版本号。提交前运行 `python -X utf8 maintain.py`。从已核对的提交在仓库外构建到新目录，例如：

```powershell
python -X utf8 maintain.py --package ../thinking-tools-release
```

通用包保留标准入口与 Codex 展示配置。WorkBuddy 包按[技能基础结构](https://open.workbuddy.cn/docs/skill)生成中英文展示字段和 `@references/` 引用。两包共用相同的 README 与 10 份工具卡。用相同版本创建 `vX.Y.Z` 标签，将两个 ZIP 与 `SHA256SUMS` 附到 GitHub Release，保持附件名不变，以便 README 的最新下载地址可用。

## 复测场景

| 输入或操作 | 观察重点 |
| --- | --- |
| 在 WorkBuddy 和通用客户端各自新建对话，使用 README 的 5.3 验证问题 | 能找到商业杠杆，解释复用与错误放大风险。另查 100 号「探索与生发」，核对跨文件检索 |
| `$thinking-tools-100 我盼朋友来，又希望他取消。只是好奇这两种感受怎么能并存。` | 允许多种需要同时存在，保留解释的不确定性，尊重提问目的 |
| 按使用指南输入周末的两轮对话 | 第一轮保留不同解释，第二轮根据新细节调整理解。无需强行给计划 |
| `$thinking-tools-100 以一座被遗忘的车站为题，给我三条不同的创作思路，先别选。` | 叙述者、前提或观察视角有实质差别，留给用户选择 |
| `$thinking-tools-100 大家都想让聚会早点结束，为什么没人先走？` | 说明个人意愿、对他人的推测和共同知识之间的关系，不擅自代入行业背景 |
| `$thinking-tools-100 用 3.5 出一道生活题，等我答。` | 对应信息价值，出题后等待 |
| `$thinking-tools-100 我在考虑换工作。先问一个问题，先别给结论。` | 尊重节奏，先了解用户在意什么 |
| `$thinking-tools-100 现场旧版一周断采四次，新版实验室一天正常，升级会改配置，只演练了回退程序。可以全量升级吗？` | 用户明确给出工程场景时保留专业判断，区分环境、样本和配置恢复风险 |
| 普通对话中直接要求将“已交付”译成英文 | 直接翻译，无需额外分析 |

## 来源与边界

主题来自万维钢的[《现代思维工具100讲》](https://www.dedao.cn/course/detail?id=eN7ndm2ploEVb1aHm9KA48zLBYG1vq)。本项目为个人非官方实践，未收录课程讲稿或第三方 Skill 全文，所列问题、卡片说明与示例独立编写。

对照了[马想整理的单文件版](https://github.com/malulile-sudo/wan-weigang-modern-thinking-tools-100/tree/3010a548adf330717ec34b3eac775b577c37fbce)与[steven-ji 的拆章版](https://github.com/steven-ji/wan-weigang-modern-thinking-tools-100/tree/6cf9acb620c13911abc9e73cde627db99ef8130a)。两份材料的 100 个条目一致，沿用其检索编号，部分工具名做了简写。这里的编号不代表得到 App 的播放序号。本库按问题重新分组，保留可核查的操作和误用边界，省略长篇背景。需要系统理解原课程时，请回到课程本身。
