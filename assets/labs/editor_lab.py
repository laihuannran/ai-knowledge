"""Offline regression examples for a knowledge-site editor."""
import json


def decide(existing, sources):
    trace = [{"tool": "lookup_topic", "found": existing}]
    if existing:
        return "already_covered", trace
    claims = set()
    for source, claim in sources:
        trace.append({"tool": "read_source", "source": source, "available": claim is not None})
        if claim is not None:
            claims.add(claim)
    if not claims:
        return "needs_source", trace
    if len(claims) > 1:
        return "needs_review_conflict", trace
    return "awaiting_review", trace


if __name__ == "__main__":
    cases = [
        (True, [], "already_covered"),
        (False, [("fixture-a", None)], "needs_source"),
        (False, [("fixture-a", "支持"), ("fixture-b", "不支持")], "needs_review_conflict"),
        (False, [("fixture-a", "支持")], "awaiting_review"),
    ]
    for existing, sources, expected in cases:
        status, trace = decide(existing, sources)
        assert status == expected, (status, expected)
        print(json.dumps({"status": status, "trace": trace}, ensure_ascii=False))
