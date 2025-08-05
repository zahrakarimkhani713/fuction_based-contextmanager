from concurrent.futures import ThreadPoolExecutor
import sqlite3
import threading
from contextlib import contextmanager

lock = threading.Lock()

data_list = [f"this is the {i}th term" for i in range(100)]

def save_to_db(item):
    with lock:  
        conn = sqlite3.connect("my_database.db")
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS items (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                value TEXT
            )
        """)
        cursor.execute("INSERT INTO items (value) VALUES (?)", (item,))
        conn.commit()
        conn.close()
    return f"Saved item: {item}"


@contextmanager
def using_Threadpool():
   executor =  ThreadPoolExecutor(max_workers=100) 
   results =executor.map(save_to_db, data_list)
    
   try:
        yield results
   finally:
        print("all items saved")
         
    

if __name__ == '__main__':
    with using_Threadpool() as Threads :
        for i in range(100):
            print(next(Threads))

