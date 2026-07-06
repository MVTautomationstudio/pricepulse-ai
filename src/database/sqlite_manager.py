import sqlite3
class SQLiteManager:
    def __init__(self,db='pricepulse.db'): self.db=db
    def connect(self): return sqlite3.connect(self.db)
