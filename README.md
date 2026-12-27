# ScalePlay Design Intelligence v2.0

**[Start with the v2 guide](scaleplay-web-design/V2.md)** · [Install with an agent](#install-with-a-coding-agent) · [Run the regression tests](test_v2.py)

The compatible skill name remains `scaleplay-web-design`.

| Task | What you get |
| --- | --- |
| Find resources | Search nine curated design directories with `python design.py resources` and export approved client briefs as DESIGN.md |
| Choose a direction | Nine sector presets, private client profiles and a reference study workflow |
| Review a website | Playwright screenshots, responsive measurements, text bounds and estimated contrast |
| Challenge generic design | Review prompts for repeated grids, gradients and section structures |
| Build motion | Optional GSAP, Lenis and Three.js helpers with motion preferences and cleanup |
| Check documents | PDF page renders, PDF and PPTX geometry and cross-page typography checks |
| Verify changes | Repeatable captures and a before/after report comparison |

**Try it** after [setting up Python](scaleplay-web-design/V2.md#1-set-up-the-workbench) from the skill folder.

```sh
python design.py web http://localhost:3000 --out ../private-review
```

For existing v1 projects, first back up local customizations outside the discovery folder. Move the old skill out of the discovery folder, run the installer, then merge your changes. The installer never overwrites a skill. The review tools need a host with execution access. Chat-only use provides guidance.

A portable design skill for websites and the client documents that accompany them. Start with a real audience, build around the strongest evidence, and check the finished work at reading size.

**Example brief**

> Build a photographer’s portfolio around six supplied portraits. Open with one full-bleed image, then show an indexed series and a booking path. Keep the name readable at 320 px. Use the same identity for a two-page media kit. Flag missing fees instead of inventing them.

[Website workflow](scaleplay-web-design/SKILL.md) · [Document workflow](scaleplay-web-design/references/documents.md) · [Instructions for agents](AGENTS.md)

## Install with a coding agent

Copy the URL of this repository and include it with this prompt in your target project.

> Install ScalePlay Web Design from the linked repository in this project only. Read AGENTS.md and the section of README.md for your platform. Inspect the files first. Keep existing instructions intact. Verify the installed skill and its document guide, then run the read-only check below. If you cannot access the repository, tell me which text to paste.

## Local setup

Clone this repository outside the client project using GitHub’s **Code** menu. From the cloned directory run **one** command below, replacing the last argument with an existing project directory. Requires Node.js 18 or newer. The installer copies nine files, refuses existing destinations and never calls the network. The copy step needs no additional packages.

```sh
node install.mjs codex "/path/to/project"
node install.mjs claude "/path/to/project"
node install.mjs cursor "/path/to/project"
node install.mjs antigravity "/path/to/project"
```

On Windows use a quoted path such as `"C:\Projects\Portfolio"`. For manual setup copy the entire [scaleplay-web-design](scaleplay-web-design) folder into the parent directory in the table. Open the target project in a fresh session. Codex and Antigravity share one copy.

| Tool | Project parent | First request |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `.agents/skills/` | `$scaleplay-web-design Audit the home page and booking journey. Do not edit.` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | `/scaleplay-web-design Create a case study from the supplied project notes.` |
| [Cursor](https://cursor.com/docs/skills) | `.cursor/skills/` | In Agent, select the skill from the slash menu or mention its SKILL.md and ask for a mobile header fix. |
| [Google Antigravity](https://antigravity.google/docs/skills/) | `.agents/skills/` | Ask the agent to use ScalePlay Web Design to review gallery motion and keyboard access. For remote work, include the folder in the attached project repository. |

If discovery fails, open the installed SKILL.md as context and explicitly ask the agent to follow it. For updates, review the differences and merge intentional changes. To uninstall, remove only the copied skill directory after preserving any local edits.

## Lovable

Open **Skills → Import skills → GitHub**. Paste the public GitHub URL of the [skill directory](scaleplay-web-design), including `/tree/main/scaleplay-web-design`. Select **Import from GitHub**. Check the workspace scope before importing. Select the skill from the slash menu and try `/scaleplay-web-design Review the landing page, then propose two genuinely different compositions.` See [Lovable Skills](https://docs.lovable.dev/features/skills).

## DeepSeek

In chat, paste the [v2 guide](scaleplay-web-design/V2.md) and [skill text](scaleplay-web-design/SKILL.md) before your brief. For document tasks include the [document guide](scaleplay-web-design/references/documents.md) too. With the [DeepSeek API](https://api-docs.deepseek.com/api/create-chat-completion/), put the reviewed workflow in a system message and the brief in a user message. If DeepSeek runs inside an editor, use that editor’s setup. Pasted context applies to the conversation.

> Apply ScalePlay Web Design to this HTML. Return the smallest CSS changes that keep the headline readable. Separate code observations from browser checks I still need to run.

## Emergent

Start in the target project chat. Provide SKILL.md, V2.md and references/documents.md as text or attachments where supported. If the agent can read the project files, point it to the copied folder. This method uses project context and assumes no native skill installer.

> Read ScalePlay Web Design and the document guide. Keep the current framework and data connections. Build the portfolio and a matching printable media kit. Preview both at phone and desktop widths. Leave deployment to me.

## Read-only check

> Use ScalePlay Web Design. Without editing files, identify the substitution test in the website workflow and explain how the document guide handles an overflowing locked headline. List which files you could read and which checks require a browser.

Expect an explanation of removing the logo to test brand specificity and preserving locked copy and shared type sizes while reworking the layout. A correct answer checks context availability only. For a real build, request actual viewport sizes and screenshots or an explicit list of untested states.

## Scope

This is a workflow, with no bundled fonts, JavaScript galleries, third-party skills or client assets. Rendering, browsing, file export and deployment depend on the host. The design collection table credits inspiration. Check each external asset’s own terms before including it in a project.
