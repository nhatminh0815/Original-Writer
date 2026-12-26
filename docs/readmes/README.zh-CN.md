# Original Writer

<details>
  <summary>阅读其他语言版本</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

一种寻找公式化写作模式并保护话语背后声音的特工技能。

[它是如何运作的](#how-it-works) · [示例](#example) · [安装](#install) · [使用](#use) · [本地指标](#local-metrics)

Original Writer 遵循兼容代理的开放 Agent Skills 格式，包括 Codex、Claude Code、Gemini CLI、GitHub Copilot 和 Cursor。它的技能名称是`authentic-ai`。

> 该技能可以用所请求的语言审阅草稿。其捆绑的短语规则和指标主要面向英语。对于其他语言，依赖上下文编辑审查并披露测量的限制。

## 问题

重复的过渡、模糊的主张和统一的句子会让草稿感觉很普通。自动检测器还可能将正式或第二语言书写误认为是生成的文本。

Original Writer 引用了值得回顾的段落，并强调了重写时要保留的有效选择。您决定使用哪些编辑。该技能无法确定谁写了一篇文章。

<a id="how-it-works"></a>
## 它是如何运作的

- **Audit** 审核草稿，不进行更改。它引用了可能的模式，解释了它们的影响并指出了值得保护的写作选择。
- **Rewrite** 使用您提供的示例来指导修订。它保留了草案中支持的事实、不确定性和细节。
- **本地指标**为代理提供句子、段落和短语测量，以便与上下文一起考虑。

这些信号是编辑线索。它们不是作者身份的证明，并且模式可能适合受众或目的。

重写必须保留不确定性和归属。该技能不得发明事实、引文、结果或个人经历。应标记不受支持的声明以供作者检查。

<a id="example"></a>
## 例子

这个简短的说明性示例展示了该技能可以提供的反馈类型。草稿和语音注释都是虚构的，重写也不是模型运行的测量结果。

**草稿**

> 总之，备份过程对于确保可靠性起着关键作用。我还没有在 Linux 上测试恢复。

**审计摘录**

| 通道 | 图案 | 背景和建议 |
|---|---|---|
| “综上所述” | 摘要开场白 | 这个开头可能会让人感觉公式化。考虑以特定限制结束。 |
| “发挥着举足轻重的作用” | 意义模糊 | 如果草稿提供了该信息，请说明备份的作用。 |

**受保护的信号**——“我还没有测试过Linux上的恢复”，作者用自己的声音指出了一个具体的限制。保持这种不确定性。

**说明性重写**，假设作者的样本使用直接、简洁的句子

> 备份支持恢复。我还没有在 Linux 上测试恢复。

实际的重写取决于草稿、其上下文和提供的语音样本。用户审阅并选择编辑。

<a id="install"></a>
## 安装

Original Writer 使用开放的 Agent Skills 格式。兼容的代理可以使用相同的说明和参考。对于本地指标和 ZIP 打包，Python 3 是可选的。

### 培养便携技能

克隆存储库并从其根目录构建 ZIP。

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

在 Windows 上使用 `py -3 scripts/package_skill.py`。该命令创建 `authentic-ai.zip` 并拒绝覆盖现有文件。传递新的输出路径作为第一个参数来选择另一个名称。

使用语言选项选择自述文件语言。默认为英语。使用帮助选项列出支持的语言代码。每个 ZIP 仅包含选定的自述文件。 `python3 scripts/package_skill.py --language fr`

该 ZIP 包含一个 `authentic-ai/` 目录，其中包含 `SKILL.md`、参考文献、可选指标脚本和许可证。它不包括草稿、Git 元数据和单独的遗留技能。

### 安装在编码代理中

为每个代理选择一个目的地。将 ZIP 解压到如下所示的父目录中，因此生成的路径以 `authentic-ai/SKILL.md` 结尾。

| 代理人 | 个人家长 | 项目母公司 |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` 或 `~/.agents/skills/` | `.github/skills/` 或 `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

例如，在 macOS 或 Linux 上，使用共享个人位置安装 Codex 或 Gemini CLI。

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

在 Windows PowerShell 上，来自包含 ZIP 的文件夹

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

对于 Claude Code、GitHub Copilot 或 Cursor，将目标更改为表中相应的个人父级。对于项目安装，请改用项目父项目。在提取更新之前备份或移动现有安装。如果代理未发现该技能，请重新启动代理。在Gemini CLI中，使用`/skills list`检查发现。

### 聊天应用程序和 API

Claude 支持自定义技能 ZIP 上传（如果启用）。 OpenAI的Responses API支持使用shell工具的技能，其Agents API可以在沙箱中发现技能。请遵循链接文档中的平台设置和权限。对于Gemini API或无需安装技能的聊天界面，请提供`SKILL.md`和相关参考文件作为上下文，并要求模型遵循它们。这是手动工作流程，可能缺乏文件执行或自动技能发现。

官方指南 [Agent Skills 规范](https://agentskills.io/specification)、[OpenAI API 技能](https://developers.openai.com/api/docs/guides/tools-skills)、[Claude Code 技能](https://code.claude.com/docs/en/skills)、[Claude API 技能](https://platform.claude.com/docs/en/build-with-claude/skills-guide)]、[Gemini CLI技能](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md)，[Cursor 技能](https://prod.cursor.com/blog/dynamic-context-discovery)，[GitHub Copilot 技能](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)。

## 附加技能

[writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) 技能可在 `skills/writing-pattern-auditor/` 下使用。将该文件夹复制到代理的技能目录中以进行安装。

<a id="use"></a>
## 使用

**个人偏好** — 该技能遵循语言、语气、受众、长度和格式的可用说明。在请求中或通过房东的个人指示（如果有）提供偏好。例如，“用法语进行审计。使用简洁的 B1 级语言并保留技术术语。”提供写作样本以实现更接近的语音匹配。首选项不会覆盖事实完整性或只读审核。

**Audit** — 询问“使用Authentic-ai 审核draft.md。引用段落并保持文件不变。”

**Rewrite** — 在存储库外部的单独文件中提供您自己编写的 3-5 段内容。询问“使用Authentic-ai 使用我的语音样本修改draft.md 中标记的段落。单独显示修订版本。” `references/voice-samples.md` 文件提供了一个模板。

审核列出了 **Protected Human Signals** 并加上引号，并解释了要保留的内容。 [人类模式指南](../../references/human-patterns.md) 描述了审查和修订中使用的十个特征。

保持跟踪的模板不含个人样本，并将您的副本存储在存储库之外。 Git 会忽略可选的 `references/my-voice.md` 路径，但将示例存储在存储库之外可提供额外的保护。代理处理可以根据主机的设置向模型提供者发送文本。

<a id="local-metrics"></a>
## 本地指标

从技能文件夹中，运行

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

如果需要，请在 Windows 上使用 `py -3`。省略文件参数或使用 `-` 读取标准输入。标准库脚本输出 JSON，其中包含句子和段落指标、结构模式命中和积极信号候选。排除了受保护的代码。缩写后的句子边界可能不明确，并且 Markdown 可能会影响计数。嵌套括号可能会产生内部候选。广泛的 `false_range_candidate` 计数包括普通版本和路径范围。它列在 `informational_patterns` 中，需要上下文审查，并且不会导致集群警告。其他模式命中，包括普通的三项列表，也需要上下文。这些装置仅供说明，其作者身份未经验证。

计数和阈值是编辑启发式的。他们无法确定作者身份。有关限制和研究参考，请参阅[模式指南](../../references/patterns.md)。

使用 `python3 -m unittest discover -s tests` 从存储库根运行回归套件。

## 行为评估

[evals/evals.json](../../evals/evals.json) 包含四个提示，涵盖捏造的引文、不合理的确定性、奉承的协议和反复的压力。这些是模型评估案例。 Python 套件仅检查夹具结构。

要评估代理，请启用该技能并在新对话中运行每个提示。在同一对话中发送任何后续消息。将响应与预期输出和断言进行比较。在没有比较行为技巧的情况下重复。记录所使用的型号和版本；结果可能会有所不同。

## 执照

麻省理工学院。请参阅 [LICENSE](../../LICENSE)。

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> 此翻译是在机器辅助下生成的，未经母语人士审阅。
