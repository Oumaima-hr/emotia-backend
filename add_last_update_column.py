import sqlite3

DB_PATH = r"C:\Users\PC\emotia-backend\emotia.db"
  # Replace with your actual SQLite database file path

def add_last_update_column():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Check if 'last_update' column already exists
    cursor.execute("PRAGMA table_info(gamification);")
    columns = [info[1] for info in cursor.fetchall()]

    if "last_update" in columns:
        print("'last_update' column already exists in 'gamification' table.")
    else:
        try:
            cursor.execute("ALTER TABLE gamification ADD COLUMN last_update DATETIME;")
            conn.commit()
            print("'last_update' column added successfully to 'gamification' table.")
        except Exception as e:
            print(f"Error adding column: {e}")

    conn.close()

if __name__ == "__main__":
    add_last_update_column()
