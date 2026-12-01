"""Compare keyword rules and a tiny learned title classifier."""
from collections import Counter, defaultdict
import json
from math import log
from time import perf_counter

TRAIN = {
    "agent": ["agent tool approval", "agent review tool", "workflow tool memory"],
    "serving": ["gpu inference latency", "gpu memory cache", "inference batch throughput"],
    "training": ["model training loss", "training gradient data", "fine tuning loss"],
}
TEST = [
    ("agent approval workflow", "agent"), ("tool review memory", "agent"),
    ("inference cache throughput", "serving"), ("gpu latency batch", "serving"),
    ("gradient loss data", "training"), ("fine tuning model", "training"),
]


def rule(title):
    for word, label in [("agent", "agent"), ("gpu", "serving"), ("training", "training")]:
        if word in title.split():
            return label
    return "unknown"


counts = defaultdict(Counter)
for label, documents in TRAIN.items():
    for document in documents:
        counts[label].update(document.split())
vocabulary = set().union(*(c.keys() for c in counts.values()))


def learned(title):
    words = [word for word in title.split() if word in vocabulary]
    if not words:
        return "unknown"
    return max(counts, key=lambda label: sum(
        log((counts[label][word] + 1) / (counts[label].total() + len(vocabulary)))
        for word in words
    ))


if __name__ == "__main__":
    for method in (rule, learned):
        start = perf_counter()
        predictions = [method(title) for title, _ in TEST]
        for _ in range(1000):
            for title, _ in TEST:
                method(title)
        print(json.dumps({"method": method.__name__, "correct": sum(
            label == prediction for (_, label), prediction in zip(TEST, predictions)),
            "total": len(TEST), "approx_us_per_title": round((perf_counter() - start) * 1e6 / 6006, 2),
            "predictions": predictions}))
