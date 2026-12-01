"""Offline decision examples for routing knowledge-site tasks."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Task:
    kind: str
    private: bool = False
    image: bool = False
    tokens: int = 0


@dataclass(frozen=True)
class Route:
    name: str
    private_ok: bool
    vision: bool
    context_budget: int


LOCAL = Route("local-text", True, False, 8192)
CLOUD_TEXT = Route("cloud-text", False, False, 32768)
CLOUD_VISION = Route("cloud-vision", False, True, 32768)


def route(task, unavailable=()):
    if task.kind == "lookup":
        return "catalog"
    preferences = (CLOUD_VISION,) if task.image else (LOCAL, CLOUD_TEXT)
    for candidate in preferences:
        if candidate.name in unavailable:
            continue
        if task.private and not candidate.private_ok:
            continue
        if task.image and not candidate.vision:
            continue
        if task.tokens > candidate.context_budget:
            continue
        return candidate.name
    return "manual-review"


if __name__ == "__main__":
    cases = [
        ("目录精确查询", Task("lookup", private=True), (), "catalog"),
        ("短文本草稿", Task("draft", tokens=400), (), "local-text"),
        ("长公开资料", Task("draft", tokens=12000), (), "cloud-text"),
        ("公开截图", Task("draft", image=True), (), "cloud-vision"),
        ("本地超时后的公开文本", Task("draft"), ("local-text",), "cloud-text"),
        ("本地超时后的私有文本", Task("draft", private=True), ("local-text",), "manual-review"),
        ("私有截图", Task("draft", private=True, image=True), (), "manual-review"),
    ]
    for name, task, unavailable, expected in cases:
        actual = route(task, unavailable)
        assert actual == expected, (name, actual, expected)
        print(f"{name} → {actual}")
