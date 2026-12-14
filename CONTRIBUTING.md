# Adding or updating a recipe

1. Copy the closest recipe in `recipes/` and name the file after the model and size (`model-size.yaml`); `id` must match the file name.
2. Fill in only what you ran: the exact GGUF repo and file, the GPU and RAM of your box, the llama.cpp commit, and any argument you needed.
3. Quote YAML keys that look like booleans: write `"off":`, not `off:`, or YAML reads it as `false`.
4. If the model's own chat template breaks an agent, put the working template in `fixes/` and point `template:` at it. Say in `notes` what broke.
5. Leave a score `null` if you did not run that test. Never copy numbers from a model card.
6. Run `python scripts/validate.py` (needs `pyyaml` and `jsonschema`) and open a pull request with your bench report attached.

A recipe for a new GPU class is a new file, e.g. `gemma-4-26b-a4b-rtx3090.yaml`.
