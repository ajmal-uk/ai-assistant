import sqlite3
import json
from datetime import datetime
from utils.config import Config
from utils.logger import logger

class Memory:
    def __init__(self):
        self.conn = sqlite3.connect(Config.DB_PATH, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self._init_db()
        
    def _init_db(self):
        # Conversation History
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                role TEXT,
                content TEXT,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Reminders / Tasks
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS reminders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task TEXT,
                due_date DATETIME,
                status TEXT DEFAULT 'pending',
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        self.conn.commit()
        
    def add_message(self, role, content):
        self.cursor.execute('INSERT INTO history (role, content) VALUES (?, ?)', (role, content))
        self.conn.commit()
        
    def get_recent_history(self, limit=10):
        self.cursor.execute('SELECT role, content FROM history ORDER BY id DESC LIMIT ?', (limit,))
        rows = self.cursor.fetchall()
        return [{"role": r[0], "content": r[1]} for r in reversed(rows)]
        
    def add_reminder(self, task, due_date_str):
        # due_date_str format: YYYY-MM-DD HH:MM:SS
        self.cursor.execute('INSERT INTO reminders (task, due_date) VALUES (?, ?)', (task, due_date_str))
        self.conn.commit()
        logger.info(f"Reminder added: {task} at {due_date_str}")
        
    def check_due_reminders(self):
        now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        self.cursor.execute("SELECT id, task FROM reminders WHERE status='pending' AND due_date <= ?", (now,))
        due = self.cursor.fetchall()
        
        for r in due:
            # Mark as done or notified
            self.cursor.execute("UPDATE reminders SET status='notified' WHERE id=?", (r[0],))
        self.conn.commit()
        
        return [r[1] for r in due]
