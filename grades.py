import sqlite3

from score import is_valid_score


class GradeBook:
    """Luu diem vao co so du lieu SQLite."""

    def __init__(self, db_path=":memory:"):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS grades (name TEXT, score REAL)"
        )

    def add(self, name, score):
        if not is_valid_score(score):
            raise ValueError("Diem khong hop le")
        self.conn.execute("INSERT INTO grades VALUES (?, ?)", (name, score))
        self.conn.commit()

    def count(self):
        return self.conn.execute("SELECT COUNT(*) FROM grades").fetchone()[0]

    def average(self):
        return self.conn.execute("SELECT AVG(score) FROM grades").fetchone()[0]

    def close(self):
        self.conn.close()
