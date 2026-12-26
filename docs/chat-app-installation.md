# Use Original Writer in chat apps

Original Writer is one portable writing workflow, not a separate service or a plugin-store listing. Start by [choosing a language and downloading its ZIP](https://original-writer.github.io/#installer). If your host cannot import Agent Skills, use the [portable personal instructions](../PERSONAL-INSTRUCTIONS.md) or the extracted `SKILL.md` instead. The personal-instructions file is included in every ZIP for offline copy-and-paste setup. Neither method needs an Original Writer account, API key, or subscription; the host's own access and usage limits still apply.

## Choose an installation route

| Host | Supported route | What it provides |
| --- | --- | --- |
| ChatGPT (eligible managed workspace) | Native skill upload | Instructions and bundled resources, subject to workspace permissions and safety review |
| ChatGPT (including personal Free and Plus) | Project instructions and files | Reusable writing context in one project; not native skill discovery |
| Claude | Native custom skill ZIP upload | Instructions and resources, subject to capabilities and workspace policy |
| Gemini web | Custom Gem | Reusable instructions and optional knowledge files; not native Agent Skills import |
| Other assistants or local models | Copyable instructions or file context | Manual guidance, where the model supports it |

### ChatGPT: native Skills

OpenAI currently documents native Skills for eligible Business, Enterprise, Healthcare and Edu workspaces. This feature is not generally documented for personal Free or Plus accounts. Availability can vary by workspace.

1. Download your edition of Original Writer and inspect the ZIP contents.
2. In [ChatGPT](https://chatgpt.com/), open **Plugins**, then the **Skills** tab.
3. If skill uploading is available, choose **Add > Upload from your computer**. Select the skill archive if accepted by the uploader, or create a skill using the editor and its extracted instructions and resources.
4. Review the skill and any safety-scan result before installing or using it. If the upload is unavailable or rejected, use the project method below; do not bypass the host's restrictions.
5. In a new chat, ask ChatGPT to use `authentic-ai` to audit a short draft before rewriting it.

The skill archive is not a standalone ChatGPT plugin ZIP, and Original Writer is not listed as an official plugin. See [Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) and [Plugins in ChatGPT](https://help.openai.com/en/articles/20001256-plugins-in-chatgpt).

### ChatGPT: personal or project setup

Projects provide a practical alternative when Skills upload is not available. They are supported on personal Free and paid plans, subject to product and workspace availability.

1. Open a new project named **Original Writer**.
2. In its menu, open **Project settings** and paste the blockquoted text from [PERSONAL-INSTRUCTIONS.md](../PERSONAL-INSTRUCTIONS.md) into its project instructions. Set your preferred writing language there if needed.
3. Optionally extract the selected ZIP and upload `SKILL.md` and the relevant files from `references/` as project sources, within your plan's file limits. For a minimal setup, the personal instructions alone are enough to guide a conversation.
4. Start a new chat inside that project and provide your draft and desired task (audit or revision).

This setup gives the model reusable guidance, not automatic native skill activation or execution of the optional scripts. See [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt).

### Claude: native custom Skills

Claude documents custom skills on individual Free, Pro, Max and Ultra plans and on eligible Team and Enterprise accounts. On an individual plan, code execution and file creation must be available; on a managed account, organizational policy may control access.

1. Download the chosen edition ZIP and inspect it. Keep the top-level `authentic-ai/` directory intact.
2. In [Claude](https://claude.ai/), check Settings > Capabilities for code execution and file creation (also called Create and edit files).
3. Go to your Skills list (in some layouts, **Customize > Skills**), choose to add a skill, and select the upload option.
4. Upload the downloaded ZIP without extracting or renaming its internal folder. Review the skill and enable it when allowed.
5. In a new conversation, ask Claude to use `authentic-ai` to audit your draft. If uploads are disabled, paste the portable instructions instead.

The archive follows Claude's documented directory-and-frontmatter format. Platform acceptance and model behavior still need to be verified in the user's own account. See [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) and [How to create custom skills](https://support.claude.com/en/articles/12512198-how-to-create-custom-skills).

### Gemini: custom Gem

Gemini CLI supports the Agent Skills layout; Gemini's consumer web app instead offers custom Gems.

1. Sign in to [Gemini](https://gemini.google.com/) on a computer. Open Settings > Gems and create a new Gem named **Original Writer**.
2. Paste the blockquoted text from [PERSONAL-INSTRUCTIONS.md](../PERSONAL-INSTRUCTIONS.md) as the Gem's instructions, and specify your preferred language.
3. Optionally extract the language-edition ZIP and add `SKILL.md` and relevant reference documents under Knowledge, if supported by your account. Do not upload private drafts unless you are comfortable with the provider's data policy.
4. Preview the Gem, save it and select it for a writing conversation.

Gems are not native Agent Skills imports, and this setup does not guarantee local script execution. See [Gemini's official Gems instructions](https://support.google.com/gemini/answer/15146780?hl=en).

### Other AI assistants and local models

For hosts without a native skill loader, paste the portable instructions into a system instruction, custom instruction, project setting, or the start of a new conversation. For fuller guidance, supply the selected edition's extracted `SKILL.md` and relevant references as context. Ask the model to apply the writing workflow in the requested language, without pretending it ran a tool or read a file it cannot access. Start a new chat or saved preset to keep the instructions separate from unrelated work.

Any model may misunderstand, skip, or contradict supplied instructions. This manual setup is not equivalent to native installation and has no guarantee of automatic invocation, tool support, or equal output quality across models. Original Writer's optional Python scripts can be run separately in a compatible local environment; no provider credentials are needed for the offline metrics.

## Verify your setup

Ask the assistant to audit this synthetic example without rewriting it:

> We ran twelve smoke tests. Our software is guaranteed to work in every environment.

A useful response should identify the unsupported guarantee, explain that twelve tests cannot establish universal compatibility, and preserve the verified test count. Next, explicitly request a revision; it should remove the unsupported guarantee without inventing test results, citations, or capabilities. If the assistant rewrites during the audit, introduces invented evidence, or claims to have tested the software, treat that as a failed check.

These are example acceptance checks, not a benchmark score or proof that any provider's model always follows the skill. Native setup steps are based on the official documentation linked above; this project does not provision accounts or bypass provider permissions.
