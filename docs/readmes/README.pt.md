# Original Writer

<details>
  <summary>Ler noutro idioma</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Original Writer banner with a navy pen and page symbol" width="900">
</p>

Uma habilidade de agente para encontrar padrões de escrita estereotipados e proteger a voz por trás de suas palavras.

[Como funciona](#how-it-works) · [Exemplo](#example) · [Instalar](#install) · [Usar](#use) · [Métricas locais](#local-metrics)

Original Writer segue o formato aberto Agent Skills para agentes compatíveis, incluindo Codex, Claude Code, Gemini CLI, GitHub Copilot e Cursor. O nome da habilidade é `authentic-ai`.

> A habilidade pode revisar rascunhos no idioma solicitado. Suas regras e métricas de frases agrupadas são principalmente orientadas para o inglês. Para outros idiomas, conte com a revisão editorial contextual e divulgue os limites das medições.

## O problema

Transições repetidas, afirmações vagas e sentenças uniformes podem fazer com que um rascunho pareça genérico. Detectores automatizados também podem confundir escrita formal ou de segundo idioma com texto gerado.

Original Writer cita passagens que valem a pena revisar e destaca escolhas eficazes para preservar em uma reescrita. Você decide quais edições usar. A habilidade não pode determinar quem escreveu uma passagem.

<a id="how-it-works"></a>
## Como funciona

- **Audit** revisa o rascunho sem alterá-lo. Ele cita possíveis padrões, explica seus efeitos e aponta opções de escrita que valem a pena proteger.
- **Rewrite** usa exemplos que você fornece para orientar as revisões. Preserva factos fundamentados, incertezas e detalhes do projecto.
- **Métricas locais** fornecem medidas de frases, parágrafos e frases para o agente considerar juntamente com o contexto.

Os sinais são pistas editoriais. Eles não são prova de autoria e um padrão pode ser apropriado para o público ou propósito.

As reescritas devem preservar a incerteza e a atribuição. A habilidade não deve inventar fatos, citações, resultados ou experiências pessoais. As reivindicações não suportadas devem ser sinalizadas para o autor verificar.

<a id="example"></a>
## Exemplo

Este exemplo curto e ilustrativo mostra o tipo de feedback que a habilidade pode fornecer. O rascunho e a nota de voz são fictícios e a reescrita não é um resultado medido de uma execução de modelo.

**Rascunho**

> Concluindo, o processo de backup desempenha um papel fundamental para garantir a confiabilidade. Ainda não testei a restauração em Linux.

**Atrecho de auditoria**

| Passagem | Padrão | Contexto e sugestão |
|---|---|---|
| “Em conclusão” | Abridor de resumo | Essa abertura pode parecer estereotipada. Considere terminar com a limitação específica. |
| “desempenha um papel fundamental” | Significado vago | Diga o que o backup fará se o rascunho fornecer essas informações. |

**Sinal protegido** — “Ainda não testei a restauração em Linux” indica um limite específico na voz do próprio escritor. Mantenha essa incerteza.

**Reescrita ilustrativa**, assumindo que as amostras do escritor usam frases diretas e concisas

> O backup oferece suporte à recuperação. Ainda não testei a restauração em Linux.

Uma reescrita real depende do rascunho, do seu contexto e das amostras de voz fornecidas. O usuário analisa e escolhe as edições.

<a id="install"></a>
## Instalar

Original Writer usa o formato aberto Agent Skills. As mesmas instruções e referências podem ser usadas por agentes compatíveis. Python 3 é opcional para métricas locais e empacotamento ZIP.

### Desenvolva a habilidade portátil

Clone o repositório e crie um ZIP a partir de sua raiz.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Em Windows use `py -3 scripts/package_skill.py`. O comando cria `authentic-ai.zip` e se recusa a substituir um arquivo existente. Passe um novo caminho de saída como primeiro argumento para escolher outro nome.

Escolha um idioma README com a opção de idioma. O padrão é inglês. Use a opção de ajuda para listar os códigos de idioma suportados. Cada ZIP contém apenas o README selecionado. `python3 scripts/package_skill.py --language fr`

O ZIP contém um diretório `authentic-ai/` com `SKILL.md`, referências, o script de métricas opcional e a licença. Exclui rascunhos, metadados Git e a habilidade legada separada.

### Instalar em um agente de codificação

Escolha um destino para cada agente. Extraia o ZIP no diretório pai mostrado abaixo, para que o caminho resultante termine em `authentic-ai/SKILL.md`.

| Agente | Pai pessoal | Pai do projeto |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` ou `~/.agents/skills/` | `.github/skills/` ou `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Em macOS ou Linux, por exemplo, instale para Codex ou Gemini CLI usando o local pessoal compartilhado.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Em Windows PowerShell, da pasta que contém o ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Para Claude Code, GitHub Copilot ou Cursor, altere o destino para o pai pessoal correspondente na tabela. Para uma instalação de projeto, use o pai do projeto. Faça backup ou mova uma instalação existente antes de extrair uma atualização. Reinicie o agente se ele não descobrir a habilidade. Em Gemini CLI, use `/skills list` para verificar a descoberta.

### Aplicativos de bate-papo e APIs

Claude oferece suporte a uploads ZIP de habilidades personalizadas quando habilitado. O Responses API do OpenAI suporta habilidades com ferramentas de shell, e seu Agents API pode descobrir habilidades em uma sandbox. Siga a configuração e as permissões da plataforma na documentação vinculada. Para API Gemini ou interfaces de bate-papo sem instalação de habilidade, forneça `SKILL.md` e os arquivos de referência relevantes como contexto e peça ao modelo para segui-los. Este é um fluxo de trabalho manual e pode não ter execução de arquivo ou descoberta automática de habilidades.

Guias oficiais [Especificação Agent Skills](https://agentskills.io/specification), [Habilidades de API OpenAI](https://developers.openai.com/api/docs/guides/tools-skills), [Habilidades de Claude Code](https://code.claude.com/docs/en/skills), [Habilidades de API Claude](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLI habilidades](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [habilidades Cursor](https://prod.cursor.com/blog/dynamic-context-discovery), [habilidades GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Habilidade adicional

A habilidade [writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) está disponível em `skills/writing-pattern-auditor/`. Copie essa pasta no diretório de habilidades do seu agente para instalá-la.

<a id="use"></a>
## Usar

**Preferências pessoais** — A habilidade segue as instruções disponíveis para idioma, tom, público, duração e formato. Dê preferências no pedido ou através das instruções pessoais do seu anfitrião, quando disponíveis. Por exemplo, "Auditoria em francês. Use uma linguagem concisa de nível B1 e mantenha os termos técnicos". Forneça amostras de escrita para uma correspondência de voz mais próxima. As preferências não substituem a integridade factual ou a auditoria somente leitura.

**Audit** — Pergunte "Use authentic-ai para auditar draft.md. Cite passagens e deixe o arquivo inalterado."

**Rewrite** — Forneça de 3 a 5 parágrafos de sua própria escrita em um arquivo separado fora do repositório. Peça "Use authentic-ai para revisar passagens sinalizadas em draft.md usando minha amostra de voz. Mostre a revisão separadamente." O arquivo `references/voice-samples.md` fornece um modelo.

A auditoria lista **Sinais humanos protegidos** com citações e explica o que reter. O [guia de padrões humanos](../../references/human-patterns.md) descreve as dez características usadas na revisão e revisão.

Mantenha o modelo rastreado livre de amostras pessoais e armazene sua cópia fora do repositório. O caminho opcional `references/my-voice.md` é ignorado pelo Git, mas armazenar amostras fora do repositório oferece proteção adicional. O processamento do agente pode enviar texto ao provedor do modelo de acordo com as configurações do host.

<a id="local-metrics"></a>
## Métricas locais

Na pasta de habilidades, execute

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Use `py -3` em Windows se necessário. Omita o argumento do arquivo ou use `-` para ler stdin. O script da biblioteca padrão gera JSON com métricas de frases e parágrafos, ocorrências de padrões estruturais e candidatos a sinais positivos. O código cercado está excluído. Os limites das frases após as abreviações podem ser ambíguos e o Markdown pode afetar as contagens. Parênteses aninhados podem gerar um candidato interno. A ampla contagem `false_range_candidate` inclui versões comuns e intervalos de caminhos. Ele está listado em `informational_patterns`, precisa de revisão contextual e não contribui para avisos de cluster. Outros resultados de padrões, incluindo listas comuns de três itens, também requerem contexto. As luminárias são ilustrativas e sua autoria não foi verificada.

As contagens e limites são heurísticas editoriais. Eles não podem estabelecer autoria. Consulte o [guia de padrões](../../references/patterns.md) para limitações e referências de pesquisa.

Execute o conjunto de regressão a partir da raiz do repositório com `python3 -m unittest discover -s tests`.

## Avaliações comportamentais

[evals/evals.json](../../evals/evals.json) contém quatro instruções que cobrem citações fabricadas, certeza injustificada, concordância lisonjeira e pressão repetida. Estes são casos de avaliação de modelo. O conjunto Python verifica apenas a estrutura do fixture.

Para avaliar um agente, habilite a habilidade e execute cada prompt em uma nova conversa. Envie quaisquer mensagens de acompanhamento na mesma conversa. Compare as respostas com os resultados e afirmações esperados. Repita sem a habilidade de comparar comportamento. Registre o modelo e a versão utilizada; os resultados podem variar.

## Licença

MIT. Consulte [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Original Writer logo" width="80">
</p>

> Esta tradução foi gerada com auxílio de máquina e não foi revisada por um falante nativo.
