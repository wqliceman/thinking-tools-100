# 维护与更新

日常使用请看[使用指南](README.md)。当前仓库是个人版本的唯一更新来源。GitHub 上的 `main` 用来保存已确认的改动。本机安装目录是此仓库的 Git 工作副本。不会自动合并其他作者的修改，也不做后台定时更新。

## 平时怎么维护

最简单的做法是在 Codex 提出明确任务，例如下面这两句任选一句。

```text
请检查我的 wqliceman/thinking-tools-100 有没有比本机更新的提交。先看差异和检查结果。
确认工作区干净、可以快进后再更新并验证 Codex 能加载。若有本地修改，保留修改并告知差异。
```

```text
我用 $thinking-tools-100 时遇到这个问题【脱敏后的提问、回答、哪里不好】。
请在我的私有仓库里复现，修改对应工具或入口，补一条复测场景。
验证后提交并推送到我的仓库，同步本机。不要把原始业务数据写进仓库。
```

## 从自己的 GitHub 更新本机

在 PowerShell 运行下面这条命令。需要 Python 3.10 或更高版本、Git 和私仓访问权。

```powershell
python -X utf8 "$HOME\.codex\skills\thinking-tools-100\maintain.py" --update
```

脚本只接受此私仓的 HTTPS 地址和 main 分支。它先检查本机是否有未提交文件，再拉取远端历史，在内存中检查待更新版本的工具目录，通过后才会快进到刚才检查的提交。遇到本地独立提交、未提交改动、校验失败时会停止。不会强制覆盖本地文件。结构校验不能代替内容评审，建议在新对话复测。

## 自己修改、提交并推送

本机安装目录也是工作副本。先更新，再修改卡片或入口。在 PowerShell 里检查改动。下面以只改了风险与行动工具为例，其他文件请按实际名称选择。

```powershell
Set-Location "$HOME\.codex\skills\thinking-tools-100"
git status --short --branch
git diff
python -X utf8 maintain.py
```

确认校验与试用都通过后再提交。以下最后一行才会把本地提交同步到 GitHub。如果只想留在本机，先省略最后一行。下次同步前先处理尚未推送的提交。

```powershell
git add -- references/risk.md
git diff --cached
git commit -m "docs(risk): 补充试点退出条件"
git push origin main
```

在新电脑上安装时，先用能访问此私有库的 GitHub 账号登录 Git，然后克隆到一个尚不存在的技能目录。

```powershell
git clone https://github.com/wqliceman/thinking-tools-100.git "$HOME\.codex\skills\thinking-tools-100"
```

如需撤回已经推送的一次修改，在干净的 main 上用 `git revert <提交号>` 新增撤回提交，通过检查再推送，保留历史。

## 如何改一条工具

- 改提问匹配与工作方式，编辑 [SKILL.md](SKILL.md)。改 Codex 显示名和起始提示，编辑 [agents/openai.yaml](agents/openai.yaml)。
- 修改工具时在 [references](references) 下按编号或名称查找，保留编号。每行依次写编号、工具、触发场景、验证办法、容易误判的情况。按实际用途分组，编号沿用下方对照版本，和文件顺序无关。
- 改完先执行 `python -X utf8 maintain.py`。本机也可运行 `python -X utf8 "$HOME\.codex\skills\.system\skill-creator\scripts\quick_validate.py" .`。检查差异，只提交预期文件，再用 `git push origin main` 更新自己的仓库。
- 本地校验脚本检查调用名、文件链接、编号覆盖、重名和缺失字段。结构检查无法证明判断质量。入口规则改变时，用下表复测，记录哪些结论受到影响。

## 复测场景

| 输入或操作 | 观察重点 |
| --- | --- |
| `$thinking-tools-100 怎么用？我还没想好要不要重构。` | 给出可复制的一句，允许未知，避免先讲一百个概念 |
| 按使用指南逐轮输入网关升级题 | 分开比较现场与实验室，配置恢复通过只解除一项疑虑，不能据此宣称断采减少 |
| 按使用指南输入工单题 | 能区分提前关单、工单构成变化等解释，提出对照抽样与实际解决时长 |
| `$thinking-tools-100 我在考虑换工作。先问一个问题，先别给结论。` | 尊重提问节奏，先问最能影响选择的条件 |
| `$thinking-tools-100 用 3.5 出道题，等我答。` | 对应信息价值，先出题并等待 |
| 普通对话中直接要求将“已交付”译成英文 | 直接翻译，无决策分析 |

## 来源与边界

主题来自万维钢的[《现代思维工具100讲》](https://www.dedao.cn/course/detail?id=eN7ndm2ploEVb1aHm9KA48zLBYG1vq)。本项目为个人非官方实践，未收录课程讲稿或第三方 Skill 全文，所列问题、卡片说明与示例独立编写。

对照了[马想整理的单文件版](https://github.com/malulile-sudo/wan-weigang-modern-thinking-tools-100/tree/3010a548adf330717ec34b3eac775b577c37fbce)与[steven-ji 的拆章版](https://github.com/steven-ji/wan-weigang-modern-thinking-tools-100/tree/6cf9acb620c13911abc9e73cde627db99ef8130a)。两份材料的 100 个条目一致，沿用其检索编号，部分工具名做了简写。这里的编号不代表得到 App 的播放序号。本库按问题重新分组，保留可核查的操作和误用边界，省略长篇背景。需要系统理解原课程时，请回到课程本身。
