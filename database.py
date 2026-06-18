import sqlite3
import hashlib
from datetime import datetime

DB_NAME = "resume_analyzer.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user'
        )
    ''')

    # Create resumes table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS resumes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            file_name TEXT NOT NULL,
            upload_date DATETIME NOT NULL,
            extracted_text TEXT NOT NULL,
            FOREIGN KEY(user_id) REFERENCES users(id)
        )
    ''')

    # Create analysis table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS analysis (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resume_id INTEGER NOT NULL,
            ats_score INTEGER,
            summary TEXT,
            skills TEXT,
            missing_skills TEXT,
            suggestions TEXT,
            FOREIGN KEY(resume_id) REFERENCES resumes(id)
        )
    ''')
    
    # Create reports table (optional usage since reports can be dynamically generated, but we add it per requirements)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            resume_id INTEGER NOT NULL,
            report_type TEXT,
            content TEXT,
            created_at DATETIME NOT NULL,
            FOREIGN KEY(resume_id) REFERENCES resumes(id)
        )
    ''')

    # Insert default admin if not exists
    admin_email = "admin@gmail.com"
    cursor.execute("SELECT id FROM users WHERE email = ?", (admin_email,))
    if not cursor.fetchone():
        cursor.execute("INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)", 
                       ("System Admin", admin_email, hashlib.sha256("admin".encode()).hexdigest(), "admin"))

    conn.commit()
    conn.close()

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def register_user(name, email, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, 'user')", 
                       (name, email, hash_password(password)))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()

def login_user(email, password):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email, role FROM users WHERE email = ? AND password = ?", 
                   (email, hash_password(password)))
    user = cursor.fetchone()
    conn.close()
    return user

def save_resume(user_id, file_name, extracted_text):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    upload_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    cursor.execute('''
        INSERT INTO resumes (user_id, file_name, upload_date, extracted_text) 
        VALUES (?, ?, ?, ?)
    ''', (user_id, file_name, upload_date, extracted_text))
    resume_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return resume_id

def save_analysis(resume_id, ats_score, summary, skills, missing_skills, suggestions):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO analysis (resume_id, ats_score, summary, skills, missing_skills, suggestions)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (resume_id, ats_score, summary, skills, missing_skills, suggestions))
    conn.commit()
    conn.close()

def get_user_resumes(user_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM resumes WHERE user_id = ? ORDER BY upload_date DESC", (user_id,))
    resumes = cursor.fetchall()
    conn.close()
    return resumes

def get_analysis(resume_id):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM analysis WHERE resume_id = ?", (resume_id,))
    analysis = cursor.fetchone()
    conn.close()
    return analysis

def get_all_users():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, email, role FROM users")
    users = cursor.fetchall()
    conn.close()
    return users

def get_all_resumes_admin():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        SELECT r.id, u.name, u.email, r.file_name, r.upload_date 
        FROM resumes r
        JOIN users u ON r.user_id = u.id
        ORDER BY r.upload_date DESC
    ''')
    resumes = cursor.fetchall()
    conn.close()
    return resumes

# Analytics functions
def get_total_users():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM users WHERE role='user'")
    count = cursor.fetchone()[0]
    conn.close()
    return count

def get_total_resumes():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM resumes")
    count = cursor.fetchone()[0]
    conn.close()
    return count

def get_average_ats_score():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT AVG(ats_score) FROM analysis")
    avg = cursor.fetchone()[0]
    conn.close()
    return round(avg, 2) if avg else 0

def get_all_skills():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT skills FROM analysis")
    data = cursor.fetchall()
    conn.close()
    return [row[0] for row in data if row[0]]

def get_ats_scores():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT ats_score FROM analysis")
    data = cursor.fetchall()
    conn.close()
    return [row[0] for row in data if row[0] is not None]

def get_upload_trends():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("SELECT date(upload_date) as date, COUNT(*) FROM resumes GROUP BY date")
    data = cursor.fetchall()
    conn.close()
    return data
