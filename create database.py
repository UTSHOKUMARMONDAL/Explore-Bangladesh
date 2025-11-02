import sqlite3
def cr_db():
    con=sqlite3.connect(database="explore_bangladesh.db")
    cur=con.cursor()
    cur.execute("CREATE TABLE IF NOT EXISTS utsho(id INTEGER PRIMARY KEY AUTOINCREMENT,district text,tourist_spot text,hotels text,hotelcnt text,agency text,agencycnt text)")
    con.commit()
cr_db()