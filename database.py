import sqlite3
import json
from datetime import datetime, date
from typing import Optional, Dict, List

class Database:
    def __init__(self, db_path="bot_database.db"):
        self.db_path = db_path
        self.init_db()
    
    def _connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def init_db(self):
        conn = self._connect()
        c = conn.cursor()
        
        # Users table
        c.execute("""
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT,
                first_name TEXT,
                last_name TEXT,
                language TEXT DEFAULT 'en',
                diamonds INTEGER DEFAULT 0,
                total_diamonds_earned INTEGER DEFAULT 0,
                joined_date TEXT,
                is_banned INTEGER DEFAULT 0
            )
        """)
        
        # Daily usage table
        c.execute("""
            CREATE TABLE IF NOT EXISTS daily_usage (
                user_id INTEGER,
                usage_date TEXT,
                count INTEGER DEFAULT 0,
                PRIMARY KEY (user_id, usage_date)
            )
        """)
        
        # Redeem codes table
        c.execute("""
            CREATE TABLE IF NOT EXISTS redeem_codes (
                code TEXT PRIMARY KEY,
                diamonds INTEGER DEFAULT 12,
                used INTEGER DEFAULT 0,
                used_by INTEGER,
                used_date TEXT,
                created_date TEXT
            )
        """)
        
        # Avatar history
        c.execute("""
            CREATE TABLE IF NOT EXISTS avatar_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                avatar_url TEXT,
                style TEXT,
                created_at TEXT
            )
        """)
        
        # Shared links tracking
        c.execute("""
            CREATE TABLE IF NOT EXISTS shared_links (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                shared_with INTEGER,
                claimed INTEGER DEFAULT 0,
                shared_date TEXT
            )
        """)
        
        conn.commit()
        conn.close()
    
    # ============== User Methods ==============
    def get_user(self, user_id: int) -> Optional[Dict]:
        conn = self._connect()
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
        row = c.fetchone()
        conn.close()
        if row:
            return dict(row)
        return None
    
    def create_user(self, user_id: int, username: str = "", first_name: str = "", last_name: str = "", language: str = "en"):
        conn = self._connect()
        c = conn.cursor()
        c.execute("""
            INSERT OR IGNORE INTO users (user_id, username, first_name, last_name, language, joined_date)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (user_id, username or "", first_name or "", last_name or "", language, datetime.now().isoformat()))
        conn.commit()
        conn.close()
    
    def update_user_language(self, user_id: int, language: str):
        conn = self._connect()
        c = conn.cursor()
        c.execute("UPDATE users SET language = ? WHERE user_id = ?", (language, user_id))
        conn.commit()
        conn.close()
    
    def update_user_profile(self, user_id: int, username: str, first_name: str, last_name: str):
        conn = self._connect()
        c = conn.cursor()
        c.execute("""
            UPDATE users SET username = ?, first_name = ?, last_name = ?
            WHERE user_id = ?
        """, (username or "", first_name or "", last_name or "", user_id))
        conn.commit()
        conn.close()
    
    # ============== Diamonds Methods ==============
    def add_diamonds(self, user_id: int, amount: int) -> int:
        conn = self._connect()
        c = conn.cursor()
        c.execute("UPDATE users SET diamonds = diamonds + ?, total_diamonds_earned = total_diamonds_earned + ? WHERE user_id = ?",
                  (amount, amount, user_id))
        c.execute("SELECT diamonds FROM users WHERE user_id = ?", (user_id,))
        new_balance = c.fetchone()["diamonds"]
        conn.commit()
        conn.close()
        return new_balance
    
    def spend_diamonds(self, user_id: int, amount: int) -> bool:
        conn = self._connect()
        c = conn.cursor()
        c.execute("SELECT diamonds FROM users WHERE user_id = ?", (user_id,))
        row = c.fetchone()
        if row and row["diamonds"] >= amount:
            c.execute("UPDATE users SET diamonds = diamonds - ? WHERE user_id = ?", (amount, user_id))
            conn.commit()
            conn.close()
            return True
        conn.close()
        return False
    
    def get_diamonds(self, user_id: int) -> int:
        conn = self._connect()
        c = conn.cursor()
        c.execute("SELECT diamonds FROM users WHERE user_id = ?", (user_id,))
        row = c.fetchone()
        conn.close()
        return row["diamonds"] if row else 0
    
    # ============== Daily Usage ==============
    def get_daily_count(self, user_id: int) -> int:
        today = date.today().isoformat()
        conn = self._connect()
        c = conn.cursor()
        c.execute("SELECT count FROM daily_usage WHERE user_id = ? AND usage_date = ?", (user_id, today))
        row = c.fetchone()
        conn.close()
        return row["count"] if row else 0
    
    def increment_daily_count(self, user_id: int) -> int:
        today = date.today().isoformat()
        conn = self._connect()
        c = conn.cursor()
        c.execute("""
            INSERT INTO daily_usage (user_id, usage_date, count)
            VALUES (?, ?, 1)
            ON CONFLICT(user_id, usage_date) DO UPDATE SET count = count + 1
        """, (user_id, today))
        c.execute("SELECT count FROM daily_usage WHERE user_id = ? AND usage_date = ?", (user_id, today))
        new_count = c.fetchone()["count"]
        conn.commit()
        conn.close()
        return new_count
    
    def reset_daily_count(self, user_id: int):
        conn = self._connect()
        c = conn.cursor()
        c.execute("DELETE FROM daily_usage WHERE user_id = ? AND usage_date = ?", 
                  (user_id, date.today().isoformat()))
        conn.commit()
        conn.close()
    
    # ============== Redeem Codes ==============
    def add_redeem_code(self, code: str, diamonds: int = 12):
        conn = self._connect()
        c = conn.cursor()
        c.execute("""
            INSERT OR REPLACE INTO redeem_codes (code, diamonds, created_date)
            VALUES (?, ?, ?)
        """, (code, diamonds, datetime.now().isoformat()))
        conn.commit()
        conn.close()
    
    def add_bulk_redeem_codes(self, codes: List[str], diamonds: int = 12):
        conn = self._connect()
        c = conn.cursor()
        for code in codes:
            c.execute("""
                INSERT OR IGNORE INTO redeem_codes (code, diamonds, created_date)
                VALUES (?, ?, ?)
            """, (code, diamonds, datetime.now().isoformat()))
        conn.commit()
        conn.close()
    
    def use_redeem_code(self, code: str, user_id: int) -> Optional[int]:
        conn = self._connect()
        c = conn.cursor()
        c.execute("SELECT * FROM redeem_codes WHERE code = ? AND used = 0", (code,))
        row = c.fetchone()
        if row:
            diamonds = row["diamonds"]
            c.execute("""
                UPDATE redeem_codes SET used = 1, used_by = ?, used_date = ?
                WHERE code = ?
            """, (user_id, datetime.now().isoformat(), code))
            c.execute("UPDATE users SET diamonds = diamonds + ?, total_diamonds_earned = total_diamonds_earned + ? WHERE user_id = ?",
                      (diamonds, diamonds, user_id))
            conn.commit()
            conn.close()
            return diamonds
        conn.close()
        return None
    
    def is_code_used(self, code: str) -> bool:
        conn = self._connect()
        c = conn.cursor()
        c.execute("SELECT used FROM redeem_codes WHERE code = ?", (code,))
        row = c.fetchone()
        conn.close()
        return row is not None and row["used"] == 1
    
    def get_all_codes(self) -> List[Dict]:
        conn = self._connect()
        c = conn.cursor()
        c.execute("SELECT * FROM redeem_codes ORDER BY created_date DESC")
        rows = c.fetchall()
        conn.close()
        return [dict(r) for r in rows]
    
    # ============== Avatar History ==============
    def add_avatar(self, user_id: int, avatar_url: str, style: str):
        conn = self._connect()
        c = conn.cursor()
        c.execute("""
            INSERT INTO avatar_history (user_id, avatar_url, style, created_at)
            VALUES (?, ?, ?, ?)
        """, (user_id, avatar_url, style, datetime.now().isoformat()))
        conn.commit()
        conn.close()
    
    def get_user_avatars(self, user_id: int, limit: int = 10) -> List[Dict]:
        conn = self._connect()
        c = conn.cursor()
        c.execute("""
            SELECT * FROM avatar_history WHERE user_id = ?
            ORDER BY created_at DESC LIMIT ?
        """, (user_id, limit))
        rows = c.fetchall()
        conn.close()
        return [dict(r) for r in rows]
    
    # ============== Admin Methods ==============
    def get_all_users(self) -> List[Dict]:
        conn = self._connect()
        c = conn.cursor()
        c.execute("SELECT * FROM users ORDER BY joined_date DESC")
        rows = c.fetchall()
        conn.close()
        return [dict(r) for r in rows]
    
    def get_stats(self) -> Dict:
        conn = self._connect()
        c = conn.cursor()
        total_users = c.execute("SELECT COUNT(*) as cnt FROM users").fetchone()["cnt"]
        total_diamonds = c.execute("SELECT COALESCE(SUM(total_diamonds_earned), 0) as sm FROM users").fetchone()["sm"]
        total_avatars = c.execute("SELECT COUNT(*) as cnt FROM avatar_history").fetchone()["cnt"]
        active_today = c.execute("SELECT COUNT(DISTINCT user_id) as cnt FROM daily_usage WHERE usage_date = ?",
                                 (date.today().isoformat(),)).fetchone()["cnt"]
        conn.close()
        return {
            "total_users": total_users,
            "total_diamonds": total_diamonds,
            "total_avatars": total_avatars,
            "active_today": active_today
        }

db = Database()