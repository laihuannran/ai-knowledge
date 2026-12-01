"""Print a simulated editor task as correlated JSON spans."""
import argparse
from contextlib import contextmanager
import json
from time import perf_counter
from uuid import uuid4


def run(fail=False):
    trace_id = uuid4().hex
    spans = []

    @contextmanager
    def span(name, parent=None, **attributes):
        span_id = uuid4().hex[:16]
        start = perf_counter()
        status = "ok"
        try:
            yield span_id
        except Exception:
            status = "error"
            raise
        finally:
            spans.append({
                "trace_id": trace_id, "span_id": span_id, "parent_span_id": parent,
                "name": name, "status": status,
                "duration_ms": round((perf_counter() - start) * 1000, 3),
                "attributes": attributes,
            })

    try:
        with span("editor.run", task_id="draft-1") as root:
            with span("source-review", root) as reviewer:
                with span("mcp.read", reviewer, tool="search_articles"):
                    if fail:
                        raise TimeoutError("simulated source timeout")
            with span("model.generate", root, input_tokens=120, output_tokens=30, simulated=True):
                pass
            with span("approval.request", root, outcome="awaiting_review"):
                pass
    except TimeoutError:
        pass
    return spans


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fail", action="store_true")
    args = parser.parse_args()
    for record in run(args.fail):
        print(json.dumps(record))
