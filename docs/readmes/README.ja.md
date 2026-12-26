# Original Writer

<details>
  <summary>他の言語で読む</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

定型的な文章パターンを見つけ、言葉の裏にある声を守るためのエージェント スキル。

[仕組み](#how-it-works) · [例](#example) · [インストール](#install) · [使用](#use) · [ローカルメトリクス](#local-metrics)

Original Writer は、Codex、Claude Code、Gemini CLI、GitHub Copilot、Cursor などの互換性のあるエージェントのオープン Agent Skills 形式に従います。スキル名は`authentic-ai`。

> スキルは、要求された言語で下書きをレビューできます。バンドルされているフレーズ ルールとメトリクスは主に英語指向です。他の言語については、文脈に応じた編集レビューに依存し、測定の限界を開示してください。

## 問題

度重なる移行、曖昧な主張、画一的な文章により、草案がありきたりなものに感じられることがあります。自動検出機能は、生成されたテキストを正式な言語または第 2 言語の記述と誤認する可能性もあります。

Original Writer は、検討する価値のある文章を引用し、書き直しの際に保持すべき効果的な選択肢を強調しています。どの編集を使用するかを決定します。このスキルでは、誰が文章を書いたかを判断することはできません。

<a id="how-it-works"></a>
## 仕組み

- **Audit** は、ドラフトを変更せずにレビューします。考えられるパターンを引用し、その影響を説明し、保護する価値のある書き方の選択肢を指摘します。
- **Rewrite** は、リビジョンのガイドとして提供されたサンプルを使用します。草案から裏付けられた事実、不確実性、および詳細が保持されます。
- **ローカル メトリクス** は、エージェントがコンテキストと併せて考慮するための文、段落、フレーズの測定値を提供します。

シグナルは編集上の手がかりです。これらは著者であることを証明するものではなく、パターンは対象者や目的に適している可能性があります。

リライトでは不確実性と帰属を保持する必要があります。このスキルは、事実、引用、結果、個人的な経験をでっち上げてはなりません。サポートされていないクレームには、作成者がチェックできるようにフラグを付ける必要があります。

<a id="example"></a>
## 例

この短い例は、スキルが提供できるフィードバックの種類を示しています。ドラフトと音声メモは架空のものであり、リライトはモデル実行による測定結果ではありません。

**ドラフト**

> 結論として、バックアップ プロセスは信頼性を確保する上で極めて重要な役割を果たします。 Linux での復元をまだテストしていません。

**監査の抜粋**

| 通路 | パターン | コンテキストと提案 |
|---|---|---|
| "結論は" | サマリーオープナー | このオープニングは定型的に感じられるかもしれません。代わりに、特定の制限を設けて終了することを検討してください。 |
| 「極めて重要な役割を果たしている」 | 曖昧な重要性 | ドラフトにその情報が記載されている場合、バックアップが何を行うかを述べてください。 |

**保護された信号** — 「まだ Linux での復元をテストしていません」という具体的な制限が、筆者自身の声で述べられています。その不確実性をそのままにしておきます。

**Iイラストのリライト**（ライターのサンプルが直接的で簡潔な文を使用していると仮定）

> バックアップはリカバリをサポートします。 Linux での復元をまだテストしていません。

実際の書き直しは、ドラフト、そのコンテキスト、提供された音声サンプルによって異なります。ユーザーは編集内容を確認して選択します。

<a id="install"></a>
## インストール

Original Writer は、オープンな Agent Skills 形式を使用します。互換性のあるエージェントでは、同じ手順とリファレンスを使用できます。 Python 3 は、ローカル メトリックおよび ZIP パッケージ化の場合はオプションです。

### 移植可能なスキルを構築する

リポジトリのクローンを作成し、そのルートから ZIP をビルドします。

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Windows では、`py -3 scripts/package_skill.py` を使用します。このコマンドは `authentic-ai.zip` を作成し、既存のファイルの上書きを拒否します。別の名前を選択するには、最初の引数として新しい出力パスを渡します。

言語オプションで README 言語を選択します。デフォルトは英語です。ヘルプ オプションを使用して、サポートされている言語コードを一覧表示します。各 ZIP には、選択した README のみが含まれています。 `python3 scripts/package_skill.py --language fr`

ZIP には、`SKILL.md`、参照、オプションのメトリック スクリプト、ライセンスを含む 1 つの `authentic-ai/` ディレクトリが含まれています。これには、ドラフト、Git メタデータ、および個別のレガシー スキルは含まれません。

### コーディングエージェントにインストールする

エージェントごとに 1 つの宛先を選択します。以下に示す親ディレクトリに ZIP を抽出し、結果のパスが `authentic-ai/SKILL.md` で終わるようにします。

| エージェント | 個人的な親 | プロジェクトの親 |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` または `~/.agents/skills/` | `.github/skills/` または `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

たとえば、macOS または Linux では、共有の個人の場所を使用して Codex または Gemini CLI 用にインストールします。

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Windows PowerShell で、ZIP を含むフォルダーから

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Claude Code、GitHub Copilot、または Cursor の場合、宛先をテーブル内の対応する個人の親に変更します。プロジェクトのインストールの場合は、代わりにプロジェクトの親を使用します。アップデートを抽出する前に、既存のインストールをバックアップまたは移動します。スキルが検出されない場合はエージェントを再起動します。 Gemini CLI では、`/skills list` を使用して検出を確認します。

### チャットアプリとAPI

Claude は、有効になっている場合、カスタム スキルの ZIP アップロードをサポートします。 OpenAI の Responses API はシェル ツールを使用したスキルをサポートし、その Agents API はサンドボックス内のスキルを検出できます。リンクされたドキュメントのプラットフォームのセットアップと権限に従ってください。スキルをインストールしない Gemini API またはチャット インターフェイスの場合は、`SKILL.md` と関連する参照ファイルをコンテキストとして指定し、モデルにそれらに従うように依頼します。これは手動のワークフローであり、ファイルの実行や自動スキル検出が欠けている場合があります。

公式ガイド [Agent Skills 仕様](https://agentskills.io/specification)、[OpenAI API スキル]](https://developers.openai.com/api/docs/guides/tools-skills)、[Claude Code スキル](https://code.claude.com/docs/en/skills)、[Claude API スキル]](https://platform.claude.com/docs/en/build-with-claude/skills-guide)、[Gemini CLI スキル](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md)、[Cursor]スキル](https://prod.cursor.com/blog/dynamic-context-discovery)、[GitHub Copilotスキル](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills)。

## 追加スキル

[writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) スキルは、`skills/writing-pattern-auditor/` で利用可能です。そのフォルダーをエージェントのスキル ディレクトリにコピーしてインストールします。

<a id="use"></a>
## 使用

**個人設定** — スキルは、言語、口調、対象者、長さ、形式に関して利用可能な指示に従います。リクエスト内で、または利用可能な場合はホストの個人的な指示を通じて好みを指定します。たとえば、「監査はフランス語で行います。B1 レベルの簡潔な言語を使用し、専門用語を使用してください。」音声をより正確に一致させるためのライティング サンプルを提供します。プリファレンスは、事実の整合性や読み取り専用の監査をオーバーライドしません。

**Audit** — 「authentic-ai を使用してdraft.md を監査します。文章を引用し、ファイルは変更しないでください。」と尋ねます。

**Rewrite** — 3 ～ 5 段落の独自の文章をリポジトリ外の別のファイルに提供します。 「authentic-ai を使用して、draft.md 内のフラグ付きパッセージを私の音声サンプルを使用して改訂します。改訂を個別に表示します。」と尋ねます。 `references/voice-samples.md` ファイルはテンプレートを提供します。

監査では、**保護されたヒューマン シグナル**を引用符付きでリストし、何を保持するかを説明します。 [人間パターン ガイド](../../references/human-patterns.md)] では、見直しと改訂に使用される 10 の特性について説明しています。

追跡されたテンプレートには個人的なサンプルが含まれないようにし、コピーをリポジトリの外に保存します。オプションの `references/my-voice.md` パスは Git によって無視されますが、サンプルをリポジトリの外に保存すると、追加の保護が提供されます。エージェント処理は、ホストの設定に従ってモデル プロバイダーにテキストを送信する場合があります。

<a id="local-metrics"></a>
## ローカルメトリクス

スキルフォルダーから実行します。

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

必要に応じて、Windows で `py -3` を使用します。ファイル引数を省略するか、`-` を使用して標準入力を読み取ります。標準ライブラリ スクリプトは、文と段落のメトリクス、構造パターンのヒット、および陽性シグナル候補を含む JSON を出力します。フェンスで囲まれたコードは除外されます。略語後の文の境界があいまいになる可能性があり、マークダウンがカウントに影響を与える可能性があります。ネストされた括弧により、内側の候補が生成される場合があります。幅広い `false_range_candidate` 数には、通常のバージョンとパスの範囲が含まれます。これは `informational_patterns` にリストされており、状況に応じたレビューが必要ですが、クラスター警告には影響しません。通常の 3 項目のリストなど、他のパターン ヒットにもコンテキストが必要です。備品は説明用であり、その作者は未確認です。

カウントとしきい値は編集上のヒューリスティックです。著者としての地位を確立することはできません。制限事項と研究参考資料については、[パターンガイド](../../references/patterns.md)]を参照してください。

`python3 -m unittest discover -s tests` を使用してリポジトリ ルートから回帰スイートを実行します。

## 行動評価

[evals/evals.json](../../evals/evals.json) には、捏造された引用、不当な確実性、お世辞の合意、度重なる圧力をカバーする 4 つのプロンプトが含​​まれています。これらはモデルの評価ケースです。 Python スイートは、フィクスチャ構造のみをチェックします。

エージェントを評価するには、スキルを有効にし、新しい会話で各プロンプトを実行します。同じ会話内でフォローアップ メッセージを送信します。応答を予想される出力およびアサーションと比較します。行動を比較するスキルなしで繰り返します。使用したモデルとバージョンを記録します。結果は異なる場合があります。

## ライセンス

マサチューセッツ工科大学[LICENSE](../../LICENSE)]を参照してください。

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> この翻訳は機械支援によって生成されており、ネイティブ スピーカーによるレビューは受けていません。
