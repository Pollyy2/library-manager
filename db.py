import sqlite3

class Database:
    def __init__(self, db_name):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()
        self.create_tables()
    def create_tables(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS authors (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS members (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL
            )
        ''')
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                author_id INTEGER,
                isbn TEXT NOT NULL,
                available BOOLEAN NOT NULL CHECK (available IN (0, 1)),
                FOREIGN KEY (author_id) REFERENCES authors(id)
            )
        ''')
        self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS borrowed (
                    id INTEGER PRIMARY KEY,
                    member_id INTEGER,
                    book_id INTEGER,
                    FOREIGN KEY (member_id) REFERENCES members(id),
                    FOREIGN KEY (book_id) REFERENCES books(id)
                )
        ''')
        self.connection.commit()