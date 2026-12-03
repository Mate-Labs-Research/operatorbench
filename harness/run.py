"""Run a model on one or more tasks, and grade each run against the task's key.

    python harness/run.py --model claude-opus-5-5 --questions d1019_monthly_close --trial 1
    python harness/run.py --model gemini-4-carbon --questions d1019_monthly_close d1019_sales_tax --trial 2

Models: claude-* need ANTHROPIC_API_KEY. gpt-* and o* need OPENAI_API_KEY. grok-* need XAI_API_KEY. gemini-* and the
Vertex AI partner models in VERTEX_CHAT run on Vertex AI with your Google Cloud login
(gcloud auth application-default login) and bill CB_GCP_PROJECT (or GOOGLE_CLOUD_PROJECT).

Environment:
    CB_TASKS_DIR       the folder of task folders (default: dev/tasks)
    CB_RUNS_DIR        where runs go (default: runs). Each run lands in <runs>/<model>/<task>/trial<k>/
    CB_CLAUDE_EFFORT   effort for Claude models (default: max)
    CB_OPENAI_EFFORT   reasoning effort for OpenAI models (default: max)
    CB_SYSTEM_PROMPT   neutral (the default, as in the paper) or hinted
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

KIT = pathlib.Path(__file__).resolve().parents[1]  # the kit's root folder
RUNS = pathlib.Path(os.environ.get("CB_RUNS_DIR") or KIT / "runs")
TASKS = pathlib.Path(os.environ.get("CB_TASKS_DIR") or KIT / "dev" / "tasks")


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
        return agent.Anthropic(model, effort=os.environ.get("CB_CLAUDE_EFFORT", "max"))
    if model.startswith("gpt") or model.startswith("o"):
        return agent.OpenAI(model, os.environ["OPENAI_API_KEY"], effort=os.environ.get("CB_OPENAI_EFFORT", "max"))
    if model.startswith("grok"):
        return agent.ChatCompletions(model, os.environ["XAI_API_KEY"])
    raise SystemExit(f"no provider for {model}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", required=True)
    parser.add_argument("--questions", nargs="+", required=True)
    parser.add_argument("--trial", type=int, default=1)
    parser.add_argument("--bank", default=str(TASKS), help="the folder of task folders (default: dev/tasks)")
    args = parser.parse_args()
    for name in args.questions:
        question_dir = pathlib.Path(args.bank) / name
        run_dir = RUNS / args.model / name / f"trial{args.trial}"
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
