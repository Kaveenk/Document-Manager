import sqlite3
import os

# Create documents.db file in data folder
# data/documents.db
# DB_PATH (this is a configuration(important) and that's why it is all capital

DB_PATH = os.path.join('data', 'documents.db')

# Get the connection to the db 
# Any other fuction calling bellow function will get the onnection to the db
def get_connection():
    return sqlite3.connect(DB_PATH)

# Initianlize the db
def init_db():
    conn = get_connection()
    cursor = conn.cursor() # run any query on connection we use cursor

    # documents table schema
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS documents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        path TEXT,
        thumbnail_path TEXT,
        tags TEXT,
        description TEXT,
        upload_date TEXT,
        lecture_date TEXT,
        total_pages INTEGER
        )

    '''
    )
    # id is autoincremented, 
    # It will auto incremented when ever a new record get created

    conn.commit() # Save changes permanently
    conn.close() # Close the connection


    #  conn.commit()

    # • Saves transactions: When you run SQL commands that modify data (INSERT, UPDATE, DELETE), SQLite holds those changes in a temporary state (a transaction). conn.commit() writes them permanently to the database file on your disk.
    # • Prevents data loss: If your program finishes or crashes without calling conn.commit(), all your uncommitted changes are automatically rolled back (discarded).
    # • Not needed for reading: You do not need to call commit() after running a SELECT query, because reading data does not change the database.


    # conn.close()

    # • Frees up resources: Database connections consume memory and file handles. Closing the connection tells Python and your operating system that you are done using those resources.
    # • Unlocks the database: SQLite locks the database file while changes are being made so two processes don't overwrite each other. Calling close() ensures the file lock is cleanly released so other programs or scripts can access it.
    # • Does not auto-save: Calling conn.close() without calling conn.commit() first will discard any unsaved changes.

