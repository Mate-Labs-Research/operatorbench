"""Run a model on one or more questions and grade it.

    venv/bin/python harness/run.py --model gemini-4-carbon --questions q01 q02 --trial 1

Models: gemini-* run on Vertex AI with the caller's Google Cloud login. gpt-* needs OPENAI_API_KEY.
grok-* needs XAI_API_KEY. Results land in runs/<model>/<question>/trial<k>/.
"""

from __future__ import annotations

import argparse
import json
import os
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))

import agent  # noqa: E402
from grade import grade  # noqa: E402

QB = pathlib.Path(__file__).resolve().parents[1]


VERTEX_CHAT = {
    "grok-4.20-reasoning": ("xai/grok-4.20-reasoning", "xai"),
    "gpt-oss-120b": ("openai/gpt-oss-120b-maas", "openai"),
}


def provider_for(model: str):
    if model in VERTEX_CHAT:
        return agent.VertexChat(*VERTEX_CHAT[model])
    if model.startswith("gemini"):
        return agent.Gemini(model)
    if model.startswith("claude"):
        return agent.Anthropic(model, effort=os.environ.get("QB_CLAUDE_EFFORT", "max"))
    if model.startswith("gpt") or model.startswith("o"):
        return agent.OpenAI(model, os.environ["OPENAI_API_KEY"], effort=os.environ.get("QB_OPENAI_EFFORT", "max"))
    if model.startswith("grok"):
        return agent.ChatCompletions(model, os.environ["XAI_API_KEY"])
    raise SystemExit(f"no provider for {model}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--questions", nargs="+", required=True)
    parser.add_argument("--trial", type=int, default=1)
    parser.add_argument("--bank", default=str(QB / "questions"))
    args = parser.parse_args()
    for name in args.questions:
        question_dir = pathlib.Path(args.bank) / name
        run_dir = QB / os.environ.get("QB_RUNS", "runs") / args.model / name / f"trial{args.trial}"
        result = agent.run(provider_for(args.model), question_dir, run_dir)
        key_path = question_dir / "key" / "answer_key.json"
        if key_path.exists():
            graded = grade(json.loads(key_path.read_text()), result["answer"])
            (run_dir / "grade.json").write_text(json.dumps(graded, indent=1, default=str))
            print(f"{args.model} {name} trial{args.trial}: {'PASS' if graded['passed'] else 'FAIL'} {graded['right']}/{graded['of']} | stop={result['stop']} calls={result['tool_calls']} {result['seconds']}s", flush=True)
        else:
            print(f"{args.model} {name}: no key; stop={result['stop']}", flush=True)


if __name__ == "__main__":
    main()
