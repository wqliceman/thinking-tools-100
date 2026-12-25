# 现代思维工具 100 · Thinking Tools 100

**想不明白一件事时，就从那件事说起。** 你可以带来一句听到的话、一个反复出现的念头、一段经历、一个想法，甚至只是两种说不清的矛盾感受。无需先把它变成一道选择题，也不用记工具名称。

## 选择安装方式

**现代思维工具 100 · Thinking Tools 100** 的技能名为 `thinking-tools-100`。两个发行包使用同一套 100 张工具卡，选择适合当前客户端的一份即可。先在已安装列表搜索技能名，避免重复安装。

### WorkBuddy 桌面端

1. [下载 WorkBuddy 技能包](https://github.com/wqliceman/thinking-tools-100/releases/latest/download/thinking-tools-100-workbuddy.zip)，保留 ZIP 格式。
2. 打开「专家·技能·连接器」→「技能」→「添加技能」→「上传技能」，选择下载的 ZIP。在「已安装」中确认技能已启用。详见 [WorkBuddy 官方说明](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)。
3. 新开对话，发送下方验证问题。更新时先确认本地修改已有备份，再导入新版。桌面端上传与在技能市场上架是两个独立操作。

**Windows 手动安装**也可以解压 WorkBuddy 专用包，把里面的 `thinking-tools-100` 整个文件夹放进 `%USERPROFILE%\.workbuddy\skills\`。检查文件路径为 `%USERPROFILE%\.workbuddy\skills\thinking-tools-100\SKILL.md`。重新打开已安装列表，确认「现代思维工具 100」已启用。已通过界面导入的用户无需再复制。

### 其他支持 Agent Skills 的客户端

[下载通用技能包](https://github.com/wqliceman/thinking-tools-100/releases/latest/download/thinking-tools-100.zip)。如客户端要求选择目录，解压后选择直接包含 `SKILL.md` 的 `thinking-tools-100` 文件夹。也可以把整个文件夹放入客户端指定的用户技能目录，按该客户端说明刷新。只复制入口文件会丢失工具卡。

通用包遵循 [Agent Skills 目录规范](https://agentskills.io/specification)。`agents/openai.yaml` 仅供 Codex 展示使用。日常使用无需运行脚本。两个 ZIP 和 `SHA256SUMS` 均可从[最新发行页](https://github.com/wqliceman/thinking-tools-100/releases/latest)取得，下载后可用 `Get-FileHash <文件名> -Algorithm SHA256` 核对相应的值。

### 验证是否能读到工具卡

```text
请使用 thinking-tools-100，读取 references/business.md，告诉我编号 5.3 的工具名。
再用“每新增一个客户就多一份人工维护”举例，给一个验证办法和一个容易误判的地方。
```

预期能找到「商业杠杆」，区分一次性开发和持续支持成本，说明复用也可能放大错误。若只看到技能名却读不到卡片，检查 `SKILL.md` 旁是否有 `references/` 和其中 10 个 Markdown 文件。请使用发行页的对应附件，GitHub 自动生成的 Source code 是仓库源码。

## 在 Codex 中安装

先装好 Codex，下面四种方法**任选一种**。想在多台电脑上长期使用和更新，推荐方法二。已能调用 `$thinking-tools-100` 的电脑不用重装，直接看[第一次用](#第一次用)。

### 方法一 · 让 Codex 帮你装

把下面这段话发到新电脑的 **Codex 对话框**。

```text
请从 https://github.com/wqliceman/thinking-tools-100 安装这个技能，让当前用户的所有项目都能用。
先检查同名技能，已有就保留并告诉我路径。否则装到 ~/.agents/skills/thinking-tools-100/。
有 Git 优先克隆，没有就下载 ZIP。
SKILL.md 在仓库根目录，请保留整个目录，检查 references 下的 10 个文件，告诉我怎么验证安装。
```

### 方法二 · 用 Git 安装，方便以后更新

需要 [Git](https://git-scm.com/downloads)。在 Windows PowerShell、macOS 或 Linux 终端里运行同一条命令。

```sh
git clone https://github.com/wqliceman/thinking-tools-100.git "$HOME/.agents/skills/thinking-tools-100"
```

以后在一台电脑上修改并推送到 GitHub 后，其他电脑再更新。确认本地没有未提交的修改后运行下面的命令。若提示分支分叉，请先核对改动，保留自己的版本。

```sh
git -C "$HOME/.agents/skills/thinking-tools-100" pull --ff-only
```

### 方法三 · 下载 ZIP，适合没装 Git 或需要离线拷贝

1. [下载最新 ZIP](https://github.com/wqliceman/thinking-tools-100/archive/refs/heads/main.zip)。也可在另一台电脑下载后用 U 盘带过去。
2. 解压，找到直接包含 `SKILL.md` 的文件夹 `thinking-tools-100-main`，将它改名为 `thinking-tools-100`。
3. 把**整个文件夹**放到下表的目录，缺少的目录可以新建。更新时先将旧版移出技能目录备份，再放入新版。

| 系统 | 打开目标目录 |
| --- | --- |
| Windows | 在资源管理器地址栏输入 `%USERPROFILE%\.agents\skills` |
| macOS | 在访达按 `⌘ + Shift + G`，输入 `~/.agents/skills` |
| Linux | 在文件管理器中打开 `~/.agents/skills` |

### 方法四 · 用 npx 安装

已装 Node.js 和 npm 的电脑也可以在终端使用 [Skills CLI](https://github.com/vercel-labs/skills)。按提示确认安装。

```sh
npx skills add wqliceman/thinking-tools-100 --skill thinking-tools-100 --agent codex --global
```

以后只更新这个技能，运行 `npx skills update thinking-tools-100 --global`。如果 Windows PowerShell 提示禁止运行 `npx.ps1`，把命令开头的 `npx` 换成 `npx.cmd` 即可。

### 确认装好了

在 Codex 新开对话，输入 `$` 搜索 `thinking-tools-100`。看到「现代思维工具 100 · Thinking Tools 100」后，试试下面的「第一次用」。如果没出现，重启 Codex，再检查 `SKILL.md` 和 `references` 是否直接放在 `~/.agents/skills/thinking-tools-100/` 下，避免解压时多套一层文件夹。

已有版本若装在 `~/.codex/skills/thinking-tools-100/`，继续使用原目录。更新时以实际安装路径为准。参见 [Codex 技能目录说明](https://developers.openai.com/codex/skills/)和[本仓库维护说明](https://github.com/wqliceman/thinking-tools-100/blob/main/MAINTAINING.md)。

## 第一次用

可以直接说技能名和你想理清的事。在 Codex 也可以输入 `$thinking-tools-100` 选择技能。其他客户端可先在技能列表选中它，再说下面的问题。

```text
请用 thinking-tools-100 陪我想想，为什么有些事，越是想做好，越迟迟不肯开始？
```

**最方便的问法是「我发现……我想弄明白……」**。只说前半句也行。想让它换一种方式陪你想，就加半句话，比如“先听我说完”“给个反例”“换个人的立场看”或“一次只问一个问题”。

## 同一件事，可以有不同的问法

假设你发现自己拍了很多照片，却很少翻看。换个问法，你会得到完全不同的帮助。

| 你想做什么 | 选中技能后可以这样说 |
| --- | --- |
| 弄懂现象 | 拍照当时那么开心，回来却很少翻相册。这两件事矛盾吗？ |
| 看清自己 | 如果照片不能发给任何人，我还会拍什么？陪我想想这个问题。 |
| 质疑看法 | 我觉得“拍照会让人错过当下”。帮我找最有说服力的反例。 |
| 打开思路 | 用这些照片讲一个家庭故事，给我三个出发点，先别选。 |
| 学会方法 | 用我的相册解释选择偏差，出道题看看我能不能举一反三。 |
| 做个选择 | 旅行时我在意陪伴，也想留住回忆。下次带相机还是只带手机？ |
| 回头看一看 | 上次旅行我顾着拍照，和家人闹了别扭。帮我分清当时看到了什么、想当然地认为了什么。 |

不必每次都贴完整提示。对话中直接说“换个角度”“继续问我”或“这回我想听你的建议”，就可以改变方向。

## 一次完整的对话

**第一轮，先说出矛盾**

```text
请用 thinking-tools-100 陪我想想。我盼着周末什么都不用干。可真有了一整天空闲，晚上又觉得这一天白过了。
我想理解这种感觉，先别帮我排时间表。
```

一种可能的回答如下。

> 你盼的是“这一天能由我自己支配”，晚上评价它时，用的却可能是“今天有什么值得一提的成果”。按前一个标准，安静地看半天书也很好。换成后一个标准，同样的半天可能很难交代。
>
> 还有另一种可能。你盼的是自由安排的一天，实际却一直被零碎消息打断，没真正做什么自己想做的事。
>
> 回想一下，“白过了”的感觉是在白天就有，还是到晚上回顾时才出现？

**第二轮，补一个具体细节**

```text
看书时很自在。晚上朋友问“今天干了什么”，我一时答不上来，才觉得浪费了时间。
```

> 这个细节让我更倾向于第一种解释。白天你在体验这段时间，晚上你开始想怎么向别人讲述它。一本书让你想起一位老朋友，这个下午可能很有意义，却很难用“今天完成了什么”来概括。
>
> 有个值得想想的问题。如果朋友问的是“今天书里哪一段让你停下来想了很久”，你还会给这个下午同样的评价吗？

对话到这里就可以结束。能说清「我在用两种不同的标准评价同一天」，已经是一种收获。你也可以继续问“这种解释在什么情况下不成立”，或者“我想学会自己辨认这种情况”。

## 换个话题，直接复制一句

### 人际与家庭

```text
请用 thinking-tools-100 陪我想想。家人跟我诉苦，我一给建议，对方就不愿继续说了。
从我们两个人的角度分别看看，哪些是我确实观察到的，哪些是我猜的？
```

### 阅读与独立判断

```text
请用 thinking-tools-100 陪我想想。我看到一句话“优秀的人都有长期坚持的爱好”。
先帮我把这句话最有道理的版本说清楚，再看看从它能不能推出“培养爱好就会变优秀”。
```

### 社会观察

```text
请用 thinking-tools-100 陪我想想。为什么大家私下都嫌某种人情往来麻烦，逢年过节却谁也不愿第一个停下来？
从个人处境和群体规则两个角度解释，给一个情况会反过来的例子。
```

### 想象与创作

```text
请用 thinking-tools-100 陪我想想。我想写一篇关于故乡的随笔，但总绕不开怀旧。
换三个意想不到的观察角度，各给我一个能看得见的开场画面，先别替我写全文。
```

### 学习与表达

```text
请用 thinking-tools-100 陪我想想。读书时明明看懂了，讲给别人听却说不清楚。
请拿一个生活里的例子，带我练习把知识变成自己的解释。等我回答再点评。
```

### 人生选择

```text
请用 thinking-tools-100 陪我想想。我在考虑要不要搬回离父母近的城市。我看重陪伴，也舍不得现在的生活。
先帮我分清哪些是我真正在意的，哪些是我怕将来后悔。一次问我一个问题。
```

### 工作与专业判断

```text
请用 thinking-tools-100 陪我想想。我们想换一种做事方式，但对原来的问题有多严重还没共识。
帮我找出最值得先弄清的事实，再比较保持现状、小范围试一试和全面调整的代价。
```

## 如果它答偏了，就这样接着说

| 你听到的回答 | 可以直接接一句 |
| --- | --- |
| 急着替你解决问题 | “我想先理解发生了什么，先把建议放一放。” |
| 问题都围着工作转 | “回到我刚才讲的这件事，换成当事人的语言。” |
| 介绍了一堆概念 | “只选一个最贴切的，用我刚才的细节解释。” |
| 太顺着你的想法 | “你先替另一种解释辩护，哪一条细节能把两种说法分开？” |
| 每个点子都差不多 | “把我默认的一条前提反过来，看看还能想到什么。” |
| 讲明白了，想自己掌握 | “这次你用了什么方法？换个完全不同的话题考我，先别公布答案。” |

**有没有用对，看你原来想得到什么。** 好奇时能看懂一个原因，困惑时能问出更贴切的问题，创作时能看到新方向，学习时能自己举例，做决定时能解释取舍，都有价值。

## 怎样找到它

在「已安装」中查找 `thinking-tools-100`、`Thinking Tools 100` 或「现代思维工具 100」。在 Codex 聊天框输入 `$thinking-tools-100`。普通对话也可能自动匹配。想再看用法就发 `$thinking-tools-100 怎么用？给我一句适合当前话题的问法。` 若看不到候选，先新开一个对话，输入 `$` 搜索 `thinking-tools-100`。仍找不到时参看[安装和更新](https://github.com/wqliceman/thinking-tools-100/blob/main/MAINTAINING.md)。

---

这是一套个人整理的非官方工具卡。主题参考万维钢《现代思维工具100讲》，按实际问题重组，适用条件、思考方法和例子独立编写。编号用于和公开整理版对照。见[工具入口](https://github.com/wqliceman/thinking-tools-100/blob/main/SKILL.md)及[来源、检查与更新](https://github.com/wqliceman/thinking-tools-100/blob/main/MAINTAINING.md)。
