"""Local editor project. Run with --model to use an installed Ollama model."""
import argparse
from contextlib import closing
import json
from pathlib import Path
import sqlite3
import sys
from tempfile import TemporaryDirectory
from urllib.request import Request, urlopen
from uuid import uuid4


ARTICLES = [
    ("public-1", "Hermes Agent", "Hermes Agent 可运行定时任务。", "public"),
    ("private-1", "Hermes 审稿草案", "内部草稿，等待审核。", "editor"),
]


def open_db(path):
    db = sqlite3.connect(path)
    db.execute("""CREATE TABLE IF NOT EXISTS drafts
                 (id TEXT PRIMARY KEY, body TEXT NOT NULL, sources TEXT NOT NULL,
                  state TEXT NOT NULL CHECK(state IN ('pending', 'approved')))""")
    return db


def search(topic, role):
    return [row for row in ARTICLES
            if (row[3] == "public" or role == "editor") and topic.casefold() in row[1].casefold()]


def generate(rows, model):
    context = "\n".join(f"{r[0]}: {r[2]}" for r in rows)
    if not model:
        return "模拟草稿：" + context
    payload = {"model": model, "stream": False,
               "prompt": "只根据以下测试资料写简短草稿。用给定编号引用资料，证据不足时说明。\n" + context}
    request = Request("http://127.0.0.1:11434/api/generate", json.dumps(payload).encode(),
                      {"Content-Type": "application/json"})
    with urlopen(request, timeout=60) as response:
        result = json.load(response)
    return result["response"]


def create(path, topic, role, model=None):
    run = uuid4().hex
    rows = search(topic, role)
    print(f"trace={run} step=search hits={len(rows)}", file=sys.stderr)
    if role != "editor" or not rows:
        raise ValueError("需要编辑身份和可用资料")
    try:
        body = generate(rows, model)
    except (OSError, ValueError, KeyError) as error:
        print(f"trace={run} step=generate status=error type={type(error).__name__}", file=sys.stderr)
        raise
    with closing(open_db(path)) as db, db:
        db.execute("INSERT INTO drafts VALUES (?, ?, ?, 'pending')",
                   (run, body, json.dumps([r[0] for r in rows])))
    print(f"trace={run} step=persist state=pending", file=sys.stderr)
    return run


def read(path, draft_id, role):
    if role != "editor":
        raise PermissionError("仅编辑可读草稿")
    with closing(open_db(path)) as db:
        row = db.execute("SELECT body, sources, state FROM drafts WHERE id = ?", (draft_id,)).fetchone()
    if row is None:
        raise ValueError("草稿不存在")
    return {"id": draft_id, "body": row[0], "source_ids": json.loads(row[1]), "state": row[2]}


def approve(path, draft_id, role):
    if role != "editor":
        raise PermissionError("仅编辑可审核")
    with closing(open_db(path)) as db, db:
        changed = db.execute("UPDATE drafts SET state='approved' WHERE id=? AND state='pending'",
                             (draft_id,)).rowcount
    return bool(changed)


def demo(model):
    assert [r[0] for r in search("Hermes", "visitor")] == ["public-1"]
    assert len(search("Hermes", "editor")) == 2
    with TemporaryDirectory() as directory:
        path = Path(directory) / "drafts.sqlite3"
        draft = create(path, "Hermes", "editor", model)
        print(json.dumps(read(path, draft, "editor"), ensure_ascii=False))
        assert approve(path, draft, "editor")
        assert not approve(path, draft, "editor")
        assert read(path, draft, "editor")["state"] == "approved"
        print("通过：访客过滤、草稿恢复与重复审批")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", help="installed local Ollama model")
    demo(parser.parse_args().model)
