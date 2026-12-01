"""Measure concurrent streaming requests to a local Ollama server."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from math import ceil
from time import perf_counter
from urllib.request import Request, urlopen


def call(model, prompt, output_limit):
    payload = {"model": model, "prompt": prompt, "stream": True,
               "options": {"num_predict": output_limit}}
    request = Request("http://127.0.0.1:11434/api/generate", json.dumps(payload).encode(),
                      {"Content-Type": "application/json"})
    start = perf_counter()
    first = None
    with urlopen(request, timeout=120) as response:
        for line in response:
            event = json.loads(line)
            if event.get("response") and first is None:
                first = perf_counter() - start
            if event.get("done") and first is not None:
                return {"first_seconds": first, "total_seconds": perf_counter() - start,
                        "output_tokens": event.get("eval_count", 0)}
    raise ValueError("Missing visible output or terminal event")


def bench(model, concurrency, count, prompt, output_limit):
    call(model, prompt, output_limit)
    start = perf_counter()
    good = []
    errors = []
    with ThreadPoolExecutor(max_workers=concurrency) as pool:
        for future in [pool.submit(call, model, prompt, output_limit) for _ in range(count)]:
            try:
                good.append(future.result())
            except (OSError, ValueError) as error:
                errors.append(type(error).__name__)
    elapsed = perf_counter() - start
    first = sorted(record["first_seconds"] for record in good)
    return {"model": model, "concurrency": concurrency, "count": count,
            "prompt_characters": len(prompt), "output_limit": output_limit,
            "errors": errors, "failure_rate": len(errors) / count,
            "first_p95_seconds": first[ceil(0.95 * len(first)) - 1] if first else None,
            "output_tokens_per_second": sum(row["output_tokens"] for row in good) / elapsed}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", required=True)
    parser.add_argument("--concurrency", type=int, default=4)
    parser.add_argument("--count", type=int, default=20)
    parser.add_argument("--prompt", default="Explain GPU memory in two sentences.")
    parser.add_argument("--output-limit", type=int, default=40)
    args = parser.parse_args()
    if min(args.count, args.concurrency, args.output_limit) < 1:
        parser.error("count, concurrency and output-limit must be positive")
    print(json.dumps(bench(args.model, args.concurrency, args.count, args.prompt, args.output_limit), indent=2))
