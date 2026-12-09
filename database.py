import sqlite3
from contextlib import contextmanager
from typing import Optional, List
from datetime import datetime

DB_PATH = "affiliates.db"


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                referrer_id INTEGER,
                points INTEGER DEFAULT 0,
                referrals_count INTEGER DEFAULT 0,
                joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS referrals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                referrer_id INTEGER NOT NULL,
                referred_id INTEGER NOT NULL UNIQUE,
                points_awarded INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (referrer_id) REFERENCES users(user_id),
                FOREIGN KEY (referred_id) REFERENCES users(user_id)
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                url TEXT NOT NULL,
                price TEXT,
                image_url TEXT,
                active INTEGER DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS redemptions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                points_spent INTEGER,
                reward TEXT,
                status TEXT DEFAULT 'pending',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        """)
        conn.commit()


@contextmanager
def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def get_or_create_user(user_id: int, username: str = None, first_name: str = None,
                       referrer_id: Optional[int] = None) -> dict:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM users WHERE user_id = ?", (user_id,)
        ).fetchone()

        if row:
            return dict(row)

        conn.execute(
            """INSERT INTO users (user_id, username, first_name, referrer_id)
               VALUES (?, ?, ?, ?)""",
            (user_id, username, first_name, referrer_id)
        )
        conn.commit()

        if referrer_id and referrer_id != user_id:
            from config import REFERRAL_REWARD
            conn.execute(
                "INSERT OR IGNORE INTO users (user_id) VALUES (?)", (referrer_id,)
            )
            conn.execute(
                """UPDATE users SET points = points + ?, referrals_count = referrals_count + 1
                   WHERE user_id = ?""",
                (REFERRAL_REWARD, referrer_id)
            )
            conn.execute(
                """INSERT OR IGNORE INTO referrals (referrer_id, referred_id, points_awarded)
                   VALUES (?, ?, ?)""",
                (referrer_id, user_id, REFERRAL_REWARD)
            )
            conn.commit()

        row = conn.execute(
            "SELECT * FROM users WHERE user_id = ?", (user_id,)
        ).fetchone()
        return dict(row)


def get_user(user_id: int) -> Optional[dict]:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM users WHERE user_id = ?", (user_id,)
        ).fetchone()
        return dict(row) if row else None


def get_leaderboard(limit: int = 10) -> List[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            """SELECT user_id, username, first_name, referrals_count, points
               FROM users
               WHERE referrals_count > 0
               ORDER BY referrals_count DESC, points DESC
               LIMIT ?""",
            (limit,)
        ).fetchall()
        return [dict(r) for r in rows]


def get_total_users() -> int:
    with get_connection() as conn:
        return conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]


def get_total_referrals() -> int:
    with get_connection() as conn:
        return conn.execute("SELECT COUNT(*) FROM referrals").fetchone()[0]


def add_product(title: str, url: str, description: str = "", price: str = "", image_url: str = "") -> int:
    with get_connection() as conn:
        cur = conn.execute(
            """INSERT INTO products (title, description, url, price, image_url)
               VALUES (?, ?, ?, ?, ?)""",
            (title, description, url, price, image_url)
        )
        conn.commit()
        return cur.lastrowid


def get_active_products(limit: int = 20) -> List[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            """SELECT * FROM products WHERE active = 1
               ORDER BY created_at DESC LIMIT ?""",
            (limit,)
        ).fetchall()
        return [dict(r) for r in rows]


def get_product(product_id: int) -> Optional[dict]:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT * FROM products WHERE id = ?", (product_id,)
        ).fetchone()
        return dict(row) if row else None


def deactivate_product(product_id: int):
    with get_connection() as conn:
        conn.execute("UPDATE products SET active = 0 WHERE id = ?", (product_id,))
        conn.commit()


def spend_points(user_id: int, amount: int, reward: str) -> bool:
    with get_connection() as conn:
        row = conn.execute(
            "SELECT points FROM users WHERE user_id = ?", (user_id,)
        ).fetchone()
        if not row or row["points"] < amount:
            return False
        conn.execute(
            "UPDATE users SET points = points - ? WHERE user_id = ?",
            (amount, user_id)
        )
        conn.execute(
            "INSERT INTO redemptions (user_id, points_spent, reward) VALUES (?, ?, ?)",
            (user_id, amount, reward)
        )
        conn.commit()
        return True


def get_user_redemptions(user_id: int) -> List[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            """SELECT * FROM redemptions WHERE user_id = ?
               ORDER BY created_at DESC LIMIT 10""",
            (user_id,)
        ).fetchall()
        return [dict(r) for r in rows]
