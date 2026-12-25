# GPT-Ada: a way of working you can use today

[![GPT-Ada: a way of working you can use today](guia/assets/banner-en.jpg)](https://inematds.github.io/gpt-ada/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

📖 Guide: **https://inematds.github.io/gpt-ada/guia/en/**

🎬 Video (in Portuguese): [OpenAI’s GPT-Ada: Will the best AI have a gatekeeper? 3 possible futures](https://www.youtube.com/watch?v=vVkjDy5VFv4)

🎬 Short (in Portuguese): [OpenAI’s GPT-Ada: Is the future of AI invite-only?](https://www.youtube.com/watch?v=I2K7WWea-mk)

## What it is

GPT-Ada, OpenAI’s most capable AI, is available only to selected companies and researchers. The workflow OpenAI demonstrated with it works with the models you already use: a test determines when the work is ready, and several agents split up the work. This free kit includes three worksheets: a project with a judge, including a prompt to paste into Codex or Claude Code; what the next Claude Opus will block; and what is currently public or restricted.

**The kit does not provide access to GPT-Ada or promise the same results as OpenAI.**

| Worksheet | What it’s for |
|---|---|
| [Project with a judge](kit/projeto-com-juiz.md) (in Portuguese) | Define the goal, the test, and the parts of the project, then paste the prompt |
| [The Opus 5.6 limit](kit/proximo-opus-bloqueia.md) (in Portuguese) | Find out whether Anthropic’s block affects your work |
| [Public or restricted](kit/publico-ou-fechado.md) (in Portuguese) | See what you can use as of December 23, 2026 |

## Prompt to paste into your AI

> Read the kit/projeto-com-juiz.md worksheet from the https://github.com/inematds/gpt-ada repository and work with me this way. First, ask me one question at a time to fill out the worksheet. Then propose the judge and its test cases, and wait for my approval before building. Only say “done” when you can paste the judge’s latest output.

## Where to download it

There’s no installer. The repository is https://github.com/inematds/gpt-ada.

## What we measured

On December 22, 2026, the prompt with a judge passed 49 out of 49 visible cases and 32 out of 32 held-out cases in both Codex and Claude Code. Without a judge, Claude Code also passed every case and finished faster. On a small, well-specified project, the judge provided proof without improving the result. See [teste/RESULTADO.md](teste/RESULTADO.md) (in Portuguese) for details.

## How much it costs

The guide and the kit are free, with no usage fees. To use the prompt, you need a subscription with Codex or Claude Code, and the work counts against your plan's limit. The kit doesn't list the subscription price: check the price on the official site.

- **🧠 AI:** Helps you fill out the sheet, proposes the test, splits the parts among agents, does the work, and fixes it. Each extra agent uses more of your plan's limit.
- **⚙️ Software, no AI:** The judge, a Python test that runs on your computer. It checks each answer against the answer key and shows the score, without using any AI.

## What’s in the kit

This kit helps you organize a project with AI using models available to the public today, with a test you can run yourself to see whether each case passed. Here’s what you get:

**The main pieces**

- **[A project with a judge: the sheet (in Portuguese)](kit/projeto-com-juiz.md)**: shows what to define before you open your AI: the goal, the test, the cases, the parts, the limits, and when to stop.
- **[Prompt to paste into your AI (in Portuguese)](kit/projeto-com-juiz.md)**: tells the AI to split up the work among agents, leave the test alone, and paste the score when it says the work is done.
- **[The Claude Opus 5.6 limit (in Portuguese)](kit/proximo-opus-bloqueia.md)**: shows, case by case, what Anthropic blocks when it comes to building language models and what it allows.
- **[Public or restricted (in Portuguese)](kit/publico-ou-fechado.md)**: compares what OpenAI and Anthropic make available to the public and what they restrict as of December 23, 2026.

**What else is included**

- **[Playbook (in Portuguese)](PLAYBOOK.md)**: shows you how to set up a project with a judge, from an empty folder through the final review, and what to do when something goes wrong.
- **[Example project with a judge](teste/projeto)**: includes a description of a receipt for a Brazilian payment slip that was paid late, 49 cases, and the program that shows the score for each part.
- **[Check with saved cases](teste/confere.sh)**: runs the 49 visible cases and 32 saved cases against the example code and flags any changes to the judge in the project folder.
- **[Our test results (in Portuguese)](teste/RESULTADO.md)**: compares three runs with and without a judge and explains what the test leaves unanswered.
- **[Programs the AIs delivered](teste/saidas)**: includes the code from all three runs so you can read it or check it again.
- **[Sources (in Portuguese)](FONTES.md)**: lists the sources behind the kit’s claims so you can verify them for yourself.

---

## Technical setup

- **Requirements:** A Codex or Claude Code subscription. To reproduce our test, you’ll need Python 3 and Bash. There are no dependencies to install.
- **Download:** `git clone https://github.com/inematds/gpt-ada.git`
- **Reproduce the test:** Copy `teste/projeto/` to a new folder, start your AI tool in that folder, paste `teste/pedido-com-juiz.txt`, and run `bash teste/confere.sh <folder>` when it finishes.
- **Starting score:** `python3 teste/projeto/juiz.py` shows 0 out of 49 because the program hasn’t been built yet.
- **Files:** `kit/` contains the worksheets, `teste/` contains the specification, judge, test cases, prompts, and results, and `guia/` contains the guide page.

## The process from start to finish

| Step | What happens | Command | Who does it |
|---|---|---|---|
| 1 | Check the facts and update the worksheets and `FONTES.md` | — | 🧠 session with Nei |
| 2 | Test the prompt in new folders | `claude -p "$(cat teste/pedido-com-juiz.txt)"` or `codex exec` with the same prompt | 🤖 `claude -p` / `codex exec` |
| 3 | Check against the held-out cases | `bash teste/confere.sh <folder>` | ⚙️ script |
| 4 | Build the guide in all three languages | `novo-guia.py gpt-ada --monta` and `--idiomas` (projetos-landing-guia skill) | ⚙️ script + 🤖 translator |
| 5 | Check that the guide meets the standards and review it | `pronto-para-revisar.py gpt-ada` and independent reviewer | ⚙️ script + 🤖 reviewer |
| 6 | Publish | `git push` (GitHub Pages publishes automatically) | 🤖 session |
| 7 | Add videos to the page | `guia-videos` timer | ⚙️ timer |

## Sources and license

All sources are listed in [FONTES.md](FONTES.md) (in Portuguese). To build from scratch, see [PLAYBOOK.md](PLAYBOOK.md) (in Portuguese). [MIT](LICENSE) license. This is an independent project with no affiliation with OpenAI or Anthropic.

See also: [Get More Out of GPT-6.2](https://github.com/inematds/gpt62-rende-mais), tips for using OpenAI’s public models.
