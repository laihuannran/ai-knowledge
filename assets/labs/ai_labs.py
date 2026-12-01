"""Run with Python 3.10+ and no third-party dependencies."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import subprocess
from time import perf_counter
from urllib.request import Request, urlopen


def agent(repo):
    """Run a fixed read-only workflow against the knowledge-site checkout."""
    book = json.loads((repo / "content/book.json").read_text())
    slug = "stack-hermes-agent"
    chapter = next(c for p in book["parts"] for c in p["chapters"] if slug in c["slugs"])
    article = repo / "content" / f"{slug}.md"
    official = "https://github.com/NousResearch/hermes-agent"
    if official not in article.read_text():
        raise ValueError("The article is missing the expected official reference.")
    state = subprocess.check_output(["git", "-C", str(repo), "status", "--short"], text=True)
    print(json.dumps({
        "chapter": chapter["title"],
        "draft": "Hermes Agent 可按时启动周报任务，读取主题偏好，按 Skill 规定的步骤查资料，并交付带出处的草稿。",
        "reference": official,
        "reads": ["content/book.json", str(article.relative_to(repo))],
        "git_status": state,
    }, ensure_ascii=False, indent=2))


def inference(model):
    """Measure streaming from a running local Ollama server."""
    for prompt in ("Explain GPU in one sentence.", "Context about AI inference. " * 256 + "Explain GPU in one sentence."):
        body = json.dumps({"model": model, "prompt": prompt, "stream": True,
                           "options": {"num_predict": 40, "temperature": 0}}).encode()
        request = Request("http://127.0.0.1:11434/api/generate", body, {"Content-Type": "application/json"})
        start = perf_counter()
        first = None
        with urlopen(request, timeout=120) as response:
            for line in response:
                event = json.loads(line)
                if event.get("response") and first is None:
                    first = perf_counter() - start
                if event.get("done"):
                    duration = event.get("eval_duration", 0)
                    print(json.dumps({
                        "prompt_characters": len(prompt),
                        "first_text_seconds": round(first, 3) if first is not None else None,
                        "prompt_tokens": event.get("prompt_eval_count"),
                        "prompt_eval_seconds": event.get("prompt_eval_duration", 0) / 1e9,
                        "model_load_seconds": event.get("load_duration", 0) / 1e9,
                        "generated_tokens": event.get("eval_count"),
                        "decode_tokens_per_second": round(event["eval_count"] * 1e9 / duration, 2) if duration else None,
                    }, indent=2))
                    break


def train():
    """Fit a character bigram model by counting transitions."""
    corpus = "agent reads tools. agent reads docs. agent cites sources."
    tokens = list(corpus)
    transitions = defaultdict(Counter)
    for left, right in zip(tokens, tokens[1:]):
        transitions[left][right] += 1
    after_a = transitions["a"]
    print("before P(g|a):", round(1 / len(set(tokens)), 3))
    print("after  P(g|a):", round(after_a["g"] / after_a.total(), 3))
    output = "a"
    for _ in range(12):
        next_tokens = transitions[output[-1]]
        if not next_tokens:
            break
        output += next_tokens.most_common(1)[0][0]
    print("greedy sample:", repr(output))


def ml():
    """Show one-dimensional regression, classification and clustering."""
    points = [(1, 3), (2, 5), (3, 7)]
    mean_x = sum(x for x, _ in points) / len(points)
    mean_y = sum(y for _, y in points) / len(points)
    slope = sum((x - mean_x) * (y - mean_y) for x, y in points) / sum((x - mean_x) ** 2 for x, _ in points)
    print("regression: predict y at x=4:", mean_y + slope * (4 - mean_x))
    labeled = [(2, "low"), (3, "low"), (9, "high"), (10, "high")]
    print("classification: label x=8:", min(labeled, key=lambda item: abs(item[0] - 8))[1])
    centers = [1, 9]
    for _ in range(3):
        groups = [[x for x in [1, 2, 3, 8, 9, 10] if min(centers, key=lambda c: abs(c - x)) == center]
                  for center in centers]
        centers = [sum(group) / len(group) for group in groups]
    print("clustering: centers:", centers)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lab", choices=["agent", "inference", "train", "ml"])
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--model", help="Installed local Ollama model")
    args = parser.parse_args()
    if args.lab == "agent":
        agent(args.repo)
    elif args.lab == "inference":
        if not args.model:
            parser.error("inference requires --model")
        inference(args.model)
    elif args.lab == "train":
        train()
    else:
        ml()
