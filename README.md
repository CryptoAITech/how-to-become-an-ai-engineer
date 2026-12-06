# How to Become an AI Engineer

This repository holds the student materials for the *How to Become an AI Engineer* course: lesson code, quizzes, exercises, a study plan, and the sources behind the figures. It is the companion to the YouTube course, which walks through the practical skills of an AI engineer — Python and software foundations, the math you actually use, how language models work, prompts and context, embeddings and RAG, agents and tools (including MCP), evals, fine-tuning, deployment, AI coding tools, a portfolio capstone, and landing the job. Every lesson is built around real code and recorded local demos.

**Watch the course:** [full course in one video](https://youtu.be/GmlRkdWU220) · [module-by-module playlist](https://www.youtube.com/playlist?list=PLb5Frp8G5VCo)

## How to download

You do not need to be a Git expert to get a copy of these files.

1. Open this repository on GitHub.
2. Click the green **Code** button.
3. Click **Download ZIP**.
4. Unzip the file on your computer. You should see a folder named `how-to-become-an-ai-engineer` (GitHub may append `-main` or another branch name). Open that folder and start with this README.

If you already use Git, you can clone the repository instead:

```bash
git clone https://github.com/CryptoAITech/how-to-become-an-ai-engineer.git
cd how-to-become-an-ai-engineer
```

## Prerequisites

Taken from the module `code/README.md` files (recordings used Python 3.13.5):

- **Python 3.11 or newer** (3.13.5 was used to record the demos)
- **pip** and a virtual environment (`python3 -m venv`)
- **Git**, for Module 1 and for cloning this repo
- **curl**, already used in a few HTTP demos

Needed only for some modules:

- A local model runtime for the LLM demos: the included `local_llm/server.py` stand-in (it downloads **Qwen2.5-0.5B-Instruct** from Hugging Face on first use, into `hf_home/`, which is gitignored) and, for some later lessons, **Ollama**
- **PyTorch (CPU is enough)** for the modules that run the local stand-in or sentence-transformers
- **PostgreSQL 17** with the **pgvector** extension, for the Module 5 (and related) database demos
- **Docker** and **Compose v2**, for Module 9 and 11 image demos
- **Node.js** and **npm**, for the Module 11 web app
- Optional CLI tools shown in later modules: Claude Code or Codex CLI (Module 10; used only for `--version` / `--help` in the recordings), `actionlint`, `gcloud` (cloud steps were not run)

You do not need a paid API key to follow the recorded demos.

## Modules

Watch the whole course in one video: [Full course](https://youtu.be/GmlRkdWU220). Or follow it module by module in the [playlist](https://www.youtube.com/playlist?list=PLb5Frp8G5VCo).

| Module | Folder | Video |
|---|---|---|
| 00 · Orientation | [modules/00-orientation](modules/00-orientation) | [Watch](https://youtu.be/1hEejUnzzP4) |
| 01 · Software Foundations | [modules/01-software-foundations](modules/01-software-foundations) | [Watch](https://youtu.be/c7D66MR1vC0) |
| 02 · The Math You Need | [modules/02-the-math-you-need](modules/02-the-math-you-need) | [Watch](https://youtu.be/xXfJ3VMJ6b4) |
| 03 · LLM Fundamentals | [modules/03-llm-fundamentals](modules/03-llm-fundamentals) | [Watch](https://youtu.be/p1jabvfe2ag) |
| 04 · Prompt and Context Engineering | [modules/04-prompt-and-context-engineering](modules/04-prompt-and-context-engineering) | [Watch](https://youtu.be/nNr2wwZpea4) |
| 05 · Embeddings and RAG | [modules/05-embeddings-and-rag](modules/05-embeddings-and-rag) | [Watch](https://youtu.be/_3JQtP6wUnw) |
| 06 · Agents, Tools, and MCP | [modules/06-agents-tools-and-mcp](modules/06-agents-tools-and-mcp) | [Watch](https://youtu.be/oR2L4qe9Oyc) |
| 07 · Evals and Observability | [modules/07-evals-and-observability](modules/07-evals-and-observability) | [Watch](https://youtu.be/4JE-V60QMow) |
| 08 · Fine-Tuning Basics | [modules/08-fine-tuning-basics](modules/08-fine-tuning-basics) | [Watch](https://youtu.be/-MSnY2Vp99U) |
| 09 · Deployment and LLMOps | [modules/09-deployment-and-llmops](modules/09-deployment-and-llmops) | [Watch](https://youtu.be/m_9LdvQnsVI) |
| 10 · AI Coding Tools | [modules/10-ai-coding-tools](modules/10-ai-coding-tools) | [Watch](https://youtu.be/nZQMbLglJHQ) |
| 11 · Portfolio Capstone | [modules/11-portfolio-capstone](modules/11-portfolio-capstone) | [Watch](https://youtu.be/6faLMxvBtVo) |
| 12 · Land the Job | [modules/12-land-the-job](modules/12-land-the-job) | [Watch](https://youtu.be/RnBMCguG7ms) |

Each module folder has a short README, a quiz, exercises when that module has them, and a `code/` directory with the lesson files. Module 00 has the study plan instead of lesson code. Narration scripts are not included.

## How to run the code

Work in one module at a time, from that module's `code/` folder. A typical setup looks like this (macOS / Linux):

```bash
cd modules/03-llm-fundamentals/code
python3 -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If that module has an `.env.example` (some are in a lesson subfolder, such as `lesson_1_2/` or `northwind-chat/`), copy it and fill in only what that README asks for:

```bash
cp .env.example .env               # from the folder that contains the example
```

Never commit a real `.env`. The lesson keys in the examples are placeholders (`your-key-here`, `local`, `change-me`, `sk-test-not-real`).

Windows users can use `python` in place of `python3` if that is how their install is named. Each `code/README.md` lists the exact commands for that module, including how to start the local model server when one is needed.

You can reuse the Module 3 virtual environment for Modules 4–7 (and add the extra packages listed in those modules' `requirements.txt`). Later modules often have their own pinned `requirements.txt`.

## Honest notes

- **Small local models.** The recorded LLM demos use a tiny open model (usually Qwen2.5-0.5B-Instruct, sometimes a 1.5B variant or a small coder model) running on the CPU. Answers are weaker than a frontier API. Some wrong answers are left in on purpose as teaching points.
- **Cloud steps are marked not run.** Scripts and notes for hosted deploy, vLLM serve, Unsloth-on-GPU, and similar cloud or GPU paths are in the repo so you can read them, but they were not executed for this course. Look for **not run** in the module READMEs.
- **Sample data is invented.** Job postings, resumes, example offers, demo users, and many “Northwind” records were written for the course. They are not real people, companies, or offers. Salary and certification figures in Module 12 come from cited sources in `modules/12-land-the-job/code/docs/SOURCES.md`.
- **Weights are not in this repo.** Model files (`.safetensors`, GGUF, and so on) are gitignored. The first run of a local-model lesson downloads them. Fine-tuned LoRA adapters from Module 8 are not shipped; the lesson code can recreate them.
- **Recorded outputs.** Many modules include a `_outputs/` folder with the exact terminal results from the video. If you re-run `run_demos.py`, those files will be overwritten and may differ slightly on another machine.

## License

This repository is released under the [MIT License](LICENSE).
