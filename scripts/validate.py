"""Check every recipe against schema/recipe.schema.json and that its template fix exists.
Usage: python scripts/validate.py   (needs: pip install pyyaml jsonschema)"""
import json, pathlib, sys
import yaml, jsonschema

ROOT = pathlib.Path(__file__).resolve().parent.parent
schema = json.loads((ROOT / "schema/recipe.schema.json").read_text())
errors = 0
for f in sorted((ROOT / "recipes").glob("*.yaml")):
    r = yaml.safe_load(f.read_text())
    problems = [e.message for e in jsonschema.Draft202012Validator(schema).iter_errors(json.loads(json.dumps(r, default=str)))]
    if r.get("id") != f.stem:
        problems.append(f"id '{r.get('id')}' does not match file name '{f.stem}'")
    t = r.get("template")
    if t and not (ROOT / t).is_file():
        problems.append(f"template {t} not found")
    for p in problems:
        print(f"{f.name}: {p}"); errors += 1
    if not problems:
        print(f"ok  {f.name}")
sys.exit(1 if errors else 0)
