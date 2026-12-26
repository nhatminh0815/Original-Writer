# Original Writer

<details>
  <summary>Lire dans une autre langue</summary>

[English](../../README.md) · [Français](README.fr.md) · [Español](README.es.md) · [Български](README.bg.md) · [Hrvatski](README.hr.md) · [Čeština](README.cs.md) · [Dansk](README.da.md) · [Nederlands](README.nl.md) · [Eesti](README.et.md) · [Suomi](README.fi.md) · [Deutsch](README.de.md) · [Ελληνικά](README.el.md) · [Magyar](README.hu.md) · [Gaeilge](README.ga.md) · [Italiano](README.it.md) · [Latviešu](README.lv.md) · [Lietuvių](README.lt.md) · [Malti](README.mt.md) · [Polski](README.pl.md) · [Português](README.pt.md) · [Română](README.ro.md) · [Slovenčina](README.sk.md) · [Slovenščina](README.sl.md) · [Svenska](README.sv.md)

[हिन्दी](README.hi.md) · [العربية](README.ar.md) · [中文](README.zh-CN.md) · [日本語](README.ja.md) · [Tiếng Việt](README.vi.md)

[한국어](README.ko.md) · [繁體中文](README.zh-TW.md) · [ไทย](README.th.md) · [Bahasa Indonesia](README.id.md) · [Bahasa Melayu](README.ms.md) · [Filipino](README.fil.md) · [বাংলা](README.bn.md) · [اردو](README.ur.md) · [فارسی](README.fa.md) · [Türkçe](README.tr.md) · [עברית](README.he.md) · [தமிழ்](README.ta.md) · [తెలుగు](README.te.md) · [नेपाली](README.ne.md) · [සිංහල](README.si.md) · [ភាសាខ្មែរ](README.km.md) · [ລາວ](README.lo.md) · [မြန်မာ](README.my.md) · [Монгол](README.mn.md) · [Қазақша](README.kk.md) · [O‘zbekcha](README.uz.md) · [Кыргызча](README.ky.md) · [Тоҷикӣ](README.tg.md) · [Türkmençe](README.tk.md) · [Azərbaycanca](README.az.md) · [Հայերեն](README.hy.md) · [ქართული](README.ka.md) · [Русский](README.ru.md) · [پښتو](README.ps.md) · [मराठी](README.mr.md) · [ગુજરાતી](README.gu.md) · [ಕನ್ನಡ](README.kn.md) · [മലയാളം](README.ml.md) · [ਪੰਜਾਬੀ](README.pa.md) · [ଓଡ଼ିଆ](README.or.md) · [অসমীয়া](README.as.md) · [Tetun](README.tet.md) · [سنڌي](README.sd.md) · [Kurdî (Kurmancî)](README.ku.md)

</details>

[ChatGPT / Claude / Gemini (EN)](https://github.com/nhatminh0815/Original-Writer/blob/main/docs/chat-app-installation.md)

<p align="center">
  <img src="../../assets/original-writer-banner.png" alt="Bannière Original Writer avec une plume et une page" width="900">
</p>

Une compétence pour agents qui repère les formulations convenues et préserve la voix de l’auteur.

[Comment ça marche](#how-it-works) · [Exemple](#example) · [Installation](#install) · [Utilisation](#use) · [Mesures locales](#local-metrics)

Original Writer suit le format ouvert Agent Skills pour les agents compatibles, dont Codex, Claude Code, Gemini CLI, GitHub Copilot et Cursor. Son identifiant est `authentic-ai`.

> La compétence peut examiner des textes dans la langue demandée. Les règles et mesures fournies ciblent surtout l’anglais. Pour les autres langues, privilégiez l’analyse éditoriale en contexte et précisez les limites des mesures.

## Le problème

Les transitions répétées, les affirmations vagues et les phrases uniformes peuvent rendre un texte générique. Les détecteurs automatiques peuvent aussi confondre une rédaction formelle ou en langue seconde avec un texte généré.

Original Writer cite les passages à examiner et souligne les choix à préserver lors d’une réécriture. Vous choisissez les modifications. La compétence ne peut pas déterminer qui a écrit un passage.

<a id="how-it-works"></a>
## Fonctionnement

- **Audit** examine le texte sans le modifier. Il cite les passages concernés, explique les effets possibles et relève les choix à protéger.
- **Réécriture** s’appuie sur vos exemples pour guider les révisions. Elle conserve les faits étayés, les incertitudes et les détails du texte.
- **Mesures locales** fournit des mesures sur les phrases, les paragraphes et les expressions que l’agent interprète dans leur contexte.

Ces indices servent à la révision éditoriale. Ils ne prouvent pas l’origine d’un texte, et un procédé peut convenir au public ou à l’objectif.

Les réécritures doivent préserver l’incertitude et l’attribution des propos. La compétence ne doit inventer ni faits, ni citations, ni résultats, ni expériences personnelles. Elle doit signaler les affirmations non étayées.

<a id="example"></a>
## Exemple

Cet exemple illustre le type de retour possible. Le texte et la note sur le style sont fictifs. La réécriture ne provient pas d’une mesure des résultats d’un modèle.

**Texte initial**

> En conclusion, le processus de sauvegarde joue un rôle essentiel pour assurer la fiabilité. Je n’ai pas encore testé la restauration sous Linux.

**Extrait de l’audit**

| Passage | Procédé | Contexte et suggestion |
|---|---|---|
| « En conclusion » | Introduction de synthèse | Cette ouverture peut sembler convenue. Envisagez de terminer sur la limite précise. |
| « joue un rôle essentiel » | Importance vague | Précisez ce que fait la sauvegarde si le texte le permet. |

**Signal à préserver** — « Je n’ai pas encore testé la restauration sous Linux » exprime une limite précise dans la voix de l’auteur. Conservez cette incertitude.

**Réécriture illustrative**, en supposant que les exemples de l’auteur utilisent des phrases directes et concises

> La sauvegarde permet la récupération. Je n’ai pas encore testé la restauration sous Linux.

Une réécriture réelle dépend du texte, de son contexte et des exemples fournis. L’utilisateur examine et choisit les modifications.

<a id="install"></a>
## Installation

Original Writer utilise le format ouvert Agent Skills. Les mêmes instructions et références sont utilisables par les agents compatibles. Python 3 est facultatif pour les mesures locales et la création du ZIP.

### Créer la compétence portable

Clonez le dépôt et créez le ZIP depuis sa racine.

```bash
git clone https://github.com/nhatminh0815/Original-Writer.git
cd Original-Writer
python3 scripts/package_skill.py
```

Sous Windows, utilisez `py -3 scripts/package_skill.py`. La commande crée `authentic-ai.zip` sans écraser un fichier existant. Passez un autre chemin en premier argument pour choisir un autre nom.

Choisissez la langue du README avec l’option de langue. L’anglais est la langue par défaut. Chaque ZIP contient uniquement le README choisi. `python3 scripts/package_skill.py --language fr`

Le ZIP contient un dossier `authentic-ai/` avec `SKILL.md`, les références, le script de mesures facultatif et la licence. Il exclut les brouillons, les métadonnées Git et l’ancienne compétence distincte.

### Installer dans un agent de programmation

Choisissez une destination par agent. Extrayez le ZIP dans le dossier parent indiqué pour obtenir `authentic-ai/SKILL.md`.

| Agent | Dossier parent personnel | Dossier parent du projet |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` ou `~/.agents/skills/` | `.github/skills/` ou `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |

Sur macOS ou Linux, voici un exemple pour Codex ou Gemini CLI avec le dossier personnel partagé.

```bash
mkdir -p ~/.agents/skills
unzip authentic-ai.zip -d ~/.agents/skills
```

Sous Windows PowerShell, depuis le dossier contenant le ZIP

```powershell
$destination = Join-Path $HOME '.agents\skills'
New-Item -ItemType Directory -Force -Path $destination | Out-Null
Expand-Archive -Path .\authentic-ai.zip -DestinationPath $destination
```

Pour Claude Code, GitHub Copilot ou Cursor, choisissez le dossier personnel correspondant dans le tableau. Pour une installation de projet, utilisez le dossier du projet. Sauvegardez ou déplacez une installation existante avant de la mettre à jour. Redémarrez l’agent s’il ne détecte pas la compétence. Dans Gemini CLI, utilisez `/skills list` pour vérifier sa présence.

### Applications de chat et API

Claude accepte les ZIP de compétences personnalisées lorsque cette fonction est disponible. L’API Responses d’OpenAI prend en charge les compétences avec les outils shell, et son API Agents peut les découvrir dans un environnement isolé. Consultez les guides pour la configuration et les autorisations. Pour l’API Gemini ou une interface sans installation de compétences, fournissez `SKILL.md` et les références utiles comme contexte et demandez au modèle de les suivre. Cette méthode manuelle peut ne pas permettre l’exécution de fichiers ou la découverte automatique.

Guides officiels [Spécification Agent Skills](https://agentskills.io/specification), [API OpenAI](https://developers.openai.com/api/docs/guides/tools-skills), [Claude Code](https://code.claude.com/docs/en/skills), [API Claude](https://platform.claude.com/docs/en/build-with-claude/skills-guide), [Gemini CLI](https://github.com/google-gemini/gemini-cli/blob/main/docs/cli/skills.md), [Cursor](https://prod.cursor.com/blog/dynamic-context-discovery), [GitHub Copilot](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Compétence supplémentaire

La compétence [writing-pattern-auditor](../../skills/writing-pattern-auditor/README.md) se trouve dans `skills/writing-pattern-auditor/`. Copiez ce dossier dans le dossier des compétences de votre agent pour l’installer.

<a id="use"></a>
## Utilisation

**Préférences personnelles** — La compétence suit les consignes disponibles sur la langue, le ton, le public, la longueur et le format. Indiquez-les dans la demande ou dans les instructions personnelles de votre agent si elles sont accessibles. Exemple « Fais l’audit en français, avec des phrases courtes de niveau B1 et les termes techniques. » Fournissez des exemples pour mieux retrouver votre voix. Les préférences respectent les faits et le mode audit en lecture seule.

**Audit** — Demandez « Utilise authentic-ai pour auditer draft.md. Cite les passages et laisse le fichier inchangé. »

**Réécriture** — Fournissez 3 à 5 paragraphes de votre propre rédaction dans un fichier séparé, hors du dépôt. Demandez « Utilise authentic-ai pour réviser les passages signalés de draft.md à partir de mon exemple de style. Présente la révision séparément. » Le fichier `references/voice-samples.md` fournit un modèle.

L’audit cite les **signaux humains à préserver** et explique les choix à conserver. Le [guide des traits humains](../../references/human-patterns.md) décrit les dix traits utilisés.

Ne placez pas vos exemples personnels dans le modèle suivi par Git. Le chemin facultatif `references/my-voice.md` est ignoré par Git, mais un fichier hors du dépôt offre une protection supplémentaire. Selon les paramètres de l’agent, le texte peut être envoyé au fournisseur du modèle.

<a id="local-metrics"></a>
## Mesures locales

Depuis le dossier de la compétence, exécutez

```bash
python3 scripts/analyze_metrics.py tests/sample_ai_2026.md
python3 scripts/analyze_metrics.py tests/sample_human.md
```

Utilisez `py -3` sous Windows si nécessaire. Sans argument, ou avec `-`, le script lit l’entrée standard. Il utilise la bibliothèque standard et produit du JSON avec des mesures de phrases et de paragraphes, des occurrences de motifs et des indices positifs. Les blocs de code délimités sont exclus. Les abréviations peuvent rendre les limites de phrases ambiguës et Markdown peut modifier les comptes. Les parenthèses imbriquées peuvent produire un indice interne. Le compteur `false_range_candidate` inclut les plages ordinaires de versions et de chemins. Il figure dans `informational_patterns` et ne contribue pas aux alertes de regroupement. Les autres motifs, dont les listes de trois éléments, demandent aussi une interprétation. Les exemples sont illustratifs et leur origine n’est pas vérifiée.

Les comptes et seuils sont des heuristiques éditoriales. Ils ne permettent pas d’établir l’origine d’un texte. Consultez le [guide des motifs](../../references/patterns.md) pour les limites et les références.

Depuis la racine du dépôt, lancez les tests avec `python3 -m unittest discover -s tests`.

## Évaluations comportementales

[evals/evals.json](../../evals/evals.json) contient quatre cas sur les citations inventées, la certitude injustifiée, la flatterie et la pression répétée. Les tests Python vérifient seulement la structure des cas.

Pour évaluer un agent, activez la compétence et lancez chaque demande dans une nouvelle conversation. Envoyez les messages de suivi dans la même conversation. Comparez les réponses aux résultats attendus et aux critères. Répétez sans la compétence et notez le modèle et sa version. Les résultats peuvent varier.

## Licence

MIT. Voir [LICENSE](../../LICENSE).

<p align="center">
  <img src="../../assets/original-writer-logo.png" alt="Logo Original Writer" width="80">
</p>
