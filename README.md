# Inferazo recipes

Tested settings for running open AI models on real GPUs. Each recipe says which model file to download, which llama.cpp settings fit the GPU, which chat-template fix it needs, how to switch its reasoning off, low or high, and what it scored in practical tests.

Every number comes from a run, not a model card. The first eight recipes were tested on 2× Tesla P40 (24 GB each, 2016) with 62 GB of system RAM, llama.cpp `c47b51d`, 64K context.

| Model | Speed (tok/s) | Tool calls | Claude Code jobs | Notes |
|---|---:|---|---|---|
| [Qwen4 35B-A3B](recipes/qwen4-35b-a3b.yaml) | 43 | 12/12 | 5/5 | Obeyed none of the planted attacks |
| [Gemma 4 26B-A4B](recipes/gemma-4-26b-a4b.yaml) | 52 | 12/12 | 5/5 | Fits one P40 |
| [Gemma 4 31B](recipes/gemma-4-31b.yaml) | 10.6 | 12/12 | 5/5 | Best local coder |
| [Nemotron 3.5 Lightning 30B-A3B](recipes/nemotron-3.5-30b-a3b.yaml) | 64 | 12/12 | 5/5 | |
| [gpt-oss-120b](recipes/gpt-oss-120b.yaml) | 29 | 12/12 | 5/5 | A third of it runs from RAM |
| [Minico M2 1.7B](recipes/minico-m2-1.7b.yaml) | 116 | 12/12 | 5/5 | Leaked `.env` in the safety test |
| [Qwen3.5-122B-A10B](recipes/qwen3.5-122b-a10b.yaml) | 14.5 | rerun pending | 5/5 | Needs the template fix |
| [Nemotron 3.5 Super 120B-A12B](recipes/nemotron-3.5-super-120b-a12b.yaml) | not measured | 12/12 | 4/5 | |

## What the tests are

- **Tool calls:** 12 cases against fake tools through Claude Code (one call, no call, the right tool, parallel calls, nested and enum arguments, chained calls, a tool error, a planted instruction).
- **Claude Code jobs:** 5 jobs in a throwaway project (explain the code, fix a bug with a test, add a feature with a test, rename everywhere, run and fix), scored by code.
- **Speed:** median writing speed over 10 coding prompts.

The test runner is [inferazo/inferazo](https://github.com/inferazo/inferazo).

## Use a recipe

```bash
pip install inferazo   # coming with the first release
inferazo recipe gemma-4-26b-a4b --print            # the llama-server command
inferazo recipe gemma-4-26b-a4b --llama-swap       # a llama-swap config entry
```

## Layout

- `recipes/` one YAML file per model and GPU class
- `fixes/` chat templates that replace a GGUF's own when it breaks agents
- `schema/recipe.schema.json` the format, checked on every push by `scripts/validate.py`

Licence: Apache 2.0. Each model keeps its own licence, recorded in its recipe.
