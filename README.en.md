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
