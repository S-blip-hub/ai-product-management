"""Runs the prompts for the two AI assignments (weeks 11 and 12) on an open-source model and saves the answers unedited.

    LLM_BASE_URL=http://127.0.0.1:11434/v1 LLM_MODEL=qwen2.5:7b python weekly/run_prompts.py
"""
import json, os, urllib.request
from pathlib import Path

HERE = Path(__file__).parent


def ask(prompt):
    body = {"model": os.environ["LLM_MODEL"], "temperature": 0, "seed": 1, "messages": [{"role": "user", "content": prompt}]}
    req = urllib.request.Request(os.environ["LLM_BASE_URL"] + "/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=600) as r:
        return json.load(r)["choices"][0]["message"]["content"]


prompts = json.loads((HERE / "prompts.json").read_text())
answers = {}
for p in prompts:
    text = p["prompt"]
    for name, answer in answers.items():              # a later prompt may build on an earlier answer
        text = text.replace("{" + name + "}", answer)
    answers[p["name"]] = ask(text)
    print("==", p["name"], len(answers[p["name"]]))
(HERE / "prompt-answers.json").write_text(json.dumps({"model": os.environ["LLM_MODEL"], "answers": answers}, indent=1, ensure_ascii=False))
