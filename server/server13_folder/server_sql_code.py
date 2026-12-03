import sqlite3
import bcrypt

from player_status import PlayerStatus

def get_database():
  return sqlite3.connect("player_data.db")

def init_db():
  database = get_database()

  try:

    with database:
      
      database.execute("""
        CREATE TABLE IF NOT EXISTS player_data_table
        (
          Id INTEGER PRIMARY KEY AUTOINCREMENT,
          Username TEXT UNIQUE NOT NULL,
          Created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
          Account_Status TEXT NOT NULL,
          Account_Pass TEXT NOT NULL DEFAULT 'WARNING'
        )
      """)

  finally:

    database.close()

init_db()

def login_validation(username, password):

  database = get_database()

  try:

    with database:

      row = database.execute("""
    
        SELECT Account_Pass FROM player_data_table
        WHERE Username = ?
    
      """,(username, )).fetchone()

  finally:

    database.close()

  if row is None:
    return False
  return bcrypt.checkpw(password.encode("utf-8"), row[0].encode("utf-8"))

def sign_up(username, password):

  hashed_pass = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

  database = get_database()

  try:
    
    with database:

      database.execute("""
    
        INSERT INTO player_data_table(Username, Account_Status, Account_Pass)
        VALUES (?, ?, ?)
        
      """,(username, PlayerStatus.ONLINE.value, hashed_pass))
    
      return True

  except sqlite3.IntegrityError:
    return False

  finally:

    database.close()
