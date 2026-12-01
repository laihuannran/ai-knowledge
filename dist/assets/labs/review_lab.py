"""A local SQLite walkthrough of resuming a draft and approving it once."""
import sqlite3
from contextlib import closing
from pathlib import Path
from tempfile import TemporaryDirectory


def approve(path, draft_id, reviewer):
    with closing(sqlite3.connect(path)) as db, db:
        updated = db.execute(
            "UPDATE drafts SET state = 'approved' WHERE id = ? AND state = 'pending'",
            (draft_id,),
        )
        if not updated.rowcount:
            return "no_change"
        db.execute("INSERT INTO approvals VALUES (?, ?)", (draft_id, reviewer))
        return "approved"


def main():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "review.db"
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("CREATE TABLE drafts (id TEXT PRIMARY KEY, state TEXT, body TEXT)")
            db.execute("CREATE TABLE approvals (draft_id TEXT PRIMARY KEY, reviewer TEXT NOT NULL)")
            db.execute("INSERT INTO drafts VALUES (?, ?, ?)", ("draft-1", "pending", "Hermes 草稿"))
        with closing(sqlite3.connect(path)) as db:
            restored = db.execute("SELECT state, body FROM drafts WHERE id = ?", ("draft-1",)).fetchone()
        assert restored == ("pending", "Hermes 草稿")
        print("重连后读到原草稿", restored)

        # Exercise a database failure after the state update, inside the transaction.
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("""CREATE TRIGGER fail_approval BEFORE INSERT ON approvals
                          BEGIN SELECT RAISE(ABORT, 'simulated failure'); END""")
        try:
            approve(path, "draft-1", "editor")
        except sqlite3.IntegrityError as error:
            assert str(error) == "simulated failure"
        else:
            raise AssertionError("Expected simulated failure")
        with closing(sqlite3.connect(path)) as db, db:
            assert db.execute("SELECT state FROM drafts").fetchone() == ("pending",)
            assert db.execute("SELECT COUNT(*) FROM approvals").fetchone() == (0,)
            db.execute("DROP TRIGGER fail_approval")
        print("写入失败后仍可审核")

        assert approve(path, "draft-1", "editor") == "approved"
        assert approve(path, "draft-1", "editor") == "no_change"
        with closing(sqlite3.connect(path)) as db:
            assert db.execute("SELECT state FROM drafts").fetchone() == ("approved",)
            assert db.execute("SELECT COUNT(*) FROM approvals").fetchone() == (1,)
        print("重复点击后只有一条批准记录")


if __name__ == "__main__":
    main()
