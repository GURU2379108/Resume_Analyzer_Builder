import sqlite3

conn = sqlite3.connect("resume_analyzer.db")
c = conn.cursor()

# List all tables
c.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = c.fetchall()
print("=" * 50)
print("DATABASE TABLES IN resume_analyzer.db")
print("=" * 50)

for (tname,) in tables:
    print(f"\n--- {tname} ---")
    c.execute(f"PRAGMA table_info({tname})")
    cols = c.fetchall()
    for col in cols:
        pk = " [PK]" if col[5] else ""
        nn = " NOT NULL" if col[3] else ""
        default = f" DEFAULT {col[4]}" if col[4] else ""
        print(f"  {col[1]:20s} {col[2]:10s}{pk}{nn}{default}")
    c.execute(f"SELECT COUNT(*) FROM {tname}")
    print(f"  >> Total Rows: {c.fetchone()[0]}")

# Show sample data from each table
print("\n" + "=" * 50)
print("SAMPLE DATA (first 5 rows per table)")
print("=" * 50)

for (tname,) in tables:
    print(f"\n--- {tname} ---")
    c.execute(f"SELECT * FROM {tname} LIMIT 5")
    rows = c.fetchall()
    if rows:
        c.execute(f"PRAGMA table_info({tname})")
        col_names = [col[1] for col in c.fetchall()]
        print(f"  Columns: {col_names}")
        for row in rows:
            # Truncate long text fields
            display = []
            for val in row:
                s = str(val)
                if len(s) > 60:
                    s = s[:60] + "..."
                display.append(s)
            print(f"  {display}")
    else:
        print("  (empty)")

conn.close()
