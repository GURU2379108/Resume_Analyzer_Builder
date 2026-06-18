# CHAPTER 12: EXISTING SYSTEM

---

## 12.1 Overview of Existing Systems

Several commercial and open-source systems exist that address parts of the resume analysis problem:

### 12.1.1 Jobscan
- **Type:** Commercial SaaS ($49.95/month)
- **Functionality:** Compares resumes against specific job descriptions using keyword matching
- **Limitations:** Requires a job description for every scan; no resume building; no admin panel; expensive

### 12.1.2 TopResume
- **Type:** Commercial Service ($149 one-time for expert review)
- **Functionality:** Human expert reviews resume and provides written feedback
- **Limitations:** Not AI-powered (human-dependent); slow turnaround (3–5 days); very expensive; no skill gap analysis

### 12.1.3 Resume Worded
- **Type:** Commercial SaaS ($29/month)
- **Functionality:** AI-powered resume scoring and LinkedIn profile optimization
- **Limitations:** No resume builder; no administrative features; limited free tier; no downloadable reports

### 12.1.4 Open-Source Resume Parsers
- **Examples:** Pyresparser, ResumeParser (GitHub)
- **Functionality:** NLP-based extraction of structured data (name, email, skills) from resumes
- **Limitations:** Only parse—do not analyze or score; no web interface; require technical expertise to use

## 12.2 Drawbacks of Existing Systems

| Drawback | Impact |
|----------|--------|
| High cost (subscription-based) | Inaccessible to students and job seekers in developing economies |
| No integrated resume builder | Users must use separate tools to rebuild resumes |
| No administrative oversight | Cannot be deployed institutionally (e.g., placement cells) |
| Job-description-dependent scoring | Cannot provide general ATS readiness assessment |
| No historical tracking | Users cannot track improvement over multiple resume versions |
| No downloadable analytical reports | Cannot share analysis with mentors or counselors |
| Closed-source and proprietary | Cannot be customized or self-hosted |

## 12.3 Summary

Existing systems are either expensive, fragmented (analysis-only or building-only), or lack administrative features for institutional deployment. There is no single platform that integrates AI analysis, resume building, role-based access, and administrative reporting.

---

---

# CHAPTER 13: PROPOSED SYSTEM

---

## 13.1 Overview

The proposed **AI Resume Analyzer and Resume Builder** is a unified, AI-powered web platform that addresses all identified drawbacks of existing systems. It combines five core capabilities:

1. **AI-Powered Resume Analysis** using Google Gemini 2.5 Flash
2. **ATS-Friendly Resume Builder** with PDF export
3. **Role-Based Access Control** (User and Admin)
4. **Administrative Analytics Dashboard** with data visualizations
5. **Downloadable PDF Report Generation** (5 report types)

## 13.2 Key Features of the Proposed System

### 13.2.1 For End Users (Job Seekers)
- Upload resumes in PDF or DOCX format
- Receive instant AI-generated ATS Compatibility Score (0–100)
- View professional summary, identified skills, and missing skills
- Read keyword optimization suggestions and improvement recommendations
- Build new ATS-optimized resumes using structured forms
- Download generated resumes as PDF
- View historical analysis on personal dashboard

### 13.2.2 For Administrators
- View aggregate system metrics (total users, resumes, average ATS score, top skill)
- Visualize data through Top 10 Skills bar chart, ATS Score Distribution pie chart, Upload Trends line chart
- Browse all user resumes with metadata
- Download 5 categories of PDF reports per resume: Summary, ATS Score, Skills Gap, Keyword Optimization, Improvements

## 13.3 Advantages Over Existing Systems

| Feature | Existing Systems | Proposed System |
|---------|-----------------|-----------------|
| Cost | $29–$149/month | Free / Open-Source |
| AI Model | Proprietary / None | Google Gemini 2.5 Flash |
| Resume Builder | Separate tool needed | Integrated |
| Admin Panel | Not available | Full analytics dashboard |
| PDF Reports | Limited or paid | 5 free downloadable reports |
| RBAC | Not available | User + Admin roles |
| Historical Tracking | Limited | Full history per user |
| Deployment | Cloud-only (vendor lock-in) | Local / Self-hosted |

## 13.4 System Flow Summary

```
User Registration → Login → Role Check
  ├── [User Role]
  │     ├── Upload Resume (PDF/DOCX)
  │     │     ├── Text Extraction (PyPDF2/pdfplumber/python-docx)
  │     │     ├── AI Analysis (Gemini 2.5 Flash)
  │     │     └── Display Results (Score, Skills, Suggestions)
  │     ├── Resume Builder → PDF Download
  │     └── My Dashboard → View Past Analyses
  └── [Admin Role]
        ├── View Analytics (Charts, Metrics)
        ├── Browse All Resumes
        └── Download 5 PDF Reports per Resume
```

---

---

# CHAPTER 14: FEASIBILITY STUDY

---

## 14.1 Technical Feasibility

| Aspect | Assessment | Justification |
|--------|------------|---------------|
| Programming Language | ✅ Feasible | Python 3.10+ is mature, well-documented, and has extensive AI/ML libraries |
| Web Framework | ✅ Feasible | Streamlit enables rapid prototyping without HTML/CSS/JS expertise |
| AI Integration | ✅ Feasible | Google Gemini API provides free tier with reliable JSON output |
| PDF Parsing | ✅ Feasible | PyPDF2 and pdfplumber are stable, well-maintained libraries |
| PDF Generation | ✅ Feasible | ReportLab is the industry standard for programmatic PDF creation in Python |
| Database | ✅ Feasible | SQLite requires zero configuration and ships with Python |
| Development Skills | ✅ Feasible | Team possesses required Python, SQL, and API integration skills |

**Conclusion:** The project is technically feasible with available technologies and skills.

## 14.2 Economic Feasibility

| Cost Item | Estimated Cost |
|-----------|---------------|
| Development Tools (Python, VS Code, Git) | ₹0 (Open Source) |
| Google Gemini API (Free Tier) | ₹0 |
| SQLite Database | ₹0 (Embedded, no server costs) |
| Streamlit Framework | ₹0 (Open Source) |
| Python Libraries (PyPDF2, ReportLab, etc.) | ₹0 (Open Source) |
| Hardware (existing laptop/desktop) | ₹0 (Pre-existing) |
| Hosting (local deployment) | ₹0 |
| **Total Development Cost** | **₹0** |

**Conclusion:** The project is economically feasible with zero direct costs.

## 14.3 Operational Feasibility

- **User Interface:** Streamlit provides intuitive, browser-based UI requiring no training
- **Maintenance:** Modular codebase allows independent updates to each module
- **Scalability:** SQLite handles up to ~100 concurrent users; can migrate to PostgreSQL for higher scale
- **Reliability:** Dual-parser fallback ensures robust text extraction

**Conclusion:** The project is operationally feasible for its intended deployment scope.

## 14.4 Schedule Feasibility

| Phase | Duration | Activities |
|-------|----------|------------|
| Requirements & Design | Week 1–2 | Requirements gathering, system design, database schema |
| Core Development | Week 3–6 | Authentication, PDF parsing, AI integration, database layer |
| Feature Development | Week 7–9 | Resume builder, admin dashboard, report generation |
| Testing & Debugging | Week 10–11 | Unit testing, integration testing, UAT |
| Documentation | Week 12 | Report writing, presentation preparation |
| **Total** | **12 Weeks** | |

**Conclusion:** The project is schedulable within one academic semester.

---

---

# CHAPTER 15: SOFTWARE & HARDWARE REQUIREMENTS

---

## 15.1 Software Requirements

**Table 15.1: Software Requirements Specification**

| Sr. No. | Software | Version | Purpose |
|---------|----------|---------|---------|
| 1 | Python | 3.10 or higher | Core programming language |
| 2 | Streamlit | 1.30+ | Web application framework |
| 3 | SQLite | 3.x (bundled with Python) | Embedded relational database |
| 4 | Google Generative AI SDK | Latest | Gemini API client library |
| 5 | PyPDF2 | 3.x | Primary PDF text extraction |
| 6 | pdfplumber | 0.10+ | Fallback PDF text extraction |
| 7 | python-docx | 0.8+ | DOCX text extraction |
| 8 | ReportLab | 4.x | PDF document generation |
| 9 | Pandas | 2.x | Data manipulation and analysis |
| 10 | Matplotlib | 3.x | Data visualization (charts) |
| 11 | python-pptx | 0.6+ | Presentation generation |
| 12 | pip | Latest | Python package manager |
| 13 | Operating System | Windows 10/11, macOS, Linux | Development and deployment platform |
| 14 | Web Browser | Chrome/Firefox/Edge (Latest) | Application access |
| 15 | VS Code / PyCharm | Latest | Integrated Development Environment |
| 16 | Git | Latest | Version control |

## 15.2 Hardware Requirements

**Table 15.2: Hardware Requirements Specification**

| Sr. No. | Component | Minimum Requirement | Recommended |
|---------|-----------|-------------------|-------------|
| 1 | Processor | Intel i3 / AMD Ryzen 3 (Dual Core) | Intel i5 / AMD Ryzen 5 (Quad Core) |
| 2 | RAM | 4 GB | 8 GB or higher |
| 3 | Storage | 500 MB free disk space | 2 GB free disk space |
| 4 | Display | 1366 × 768 resolution | 1920 × 1080 resolution |
| 5 | Network | Broadband Internet (for Gemini API) | Stable broadband (5+ Mbps) |
| 6 | Input Devices | Keyboard, Mouse | Standard peripherals |

---

---

# CHAPTER 16: SYSTEM ARCHITECTURE

---

## 16.1 High-Level Architecture

The AI Resume Analyzer follows a **modular, three-tier architecture** consisting of a Presentation Layer, Business Logic Layer, and Data Layer.

[INSERT ARCHITECTURE DIAGRAM HERE]

*Fig. 16.1: High-Level System Architecture Diagram*

### Architectural Layers:

```
┌─────────────────────────────────────────────────────────┐
│                 PRESENTATION LAYER                       │
│              (Streamlit Web Interface)                    │
│   ┌──────────┐ ┌──────────────┐ ┌──────────────────┐    │
│   │  Login/  │ │ Upload &     │ │ Resume Builder   │    │
│   │ Register │ │ Analyze Page │ │ Form             │    │
│   └──────────┘ └──────────────┘ └──────────────────┘    │
│   ┌──────────────────┐ ┌────────────────────────────┐   │
│   │ User Dashboard   │ │ Admin Dashboard & Reports  │   │
│   └──────────────────┘ └────────────────────────────┘   │
├─────────────────────────────────────────────────────────┤
│                 BUSINESS LOGIC LAYER                     │
│   ┌──────────────┐ ┌────────────┐ ┌────────────────┐   │
│   │ pdf_parser.py│ │ai_analyzer │ │report_generator│   │
│   │ (Text Extrac)│ │   .py      │ │    .py         │   │
│   └──────────────┘ └────────────┘ └────────────────┘   │
├─────────────────────────────────────────────────────────┤
│                    DATA LAYER                            │
│   ┌────────────────┐        ┌─────────────────────┐    │
│   │  database.py   │        │ resume_analyzer.db  │    │
│   │  (ORM/Queries) │◄──────►│ (SQLite Database)   │    │
│   └────────────────┘        └─────────────────────┘    │
├─────────────────────────────────────────────────────────┤
│               EXTERNAL SERVICE LAYER                     │
│   ┌─────────────────────────────────────────────────┐   │
│   │        Google Gemini 2.5 Flash API              │   │
│   │        (HTTPS REST / gRPC)                      │   │
│   └─────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────┘
```

*Fig. 16.2: Three-Tier Architecture with External Service Layer*

## 16.2 Component Description

| Component | File | Responsibility |
|-----------|------|---------------|
| **Presentation Layer** | `app.py` | UI rendering, user interaction, routing, session management |
| **PDF Parser** | `pdf_parser.py` | Text extraction from PDF/DOCX with dual-parser fallback |
| **AI Analyzer** | `ai_analyzer.py` | Gemini API integration, prompt construction, JSON response parsing |
| **Report Generator** | `report_generator.py` | PDF report creation, resume PDF generation via ReportLab |
| **Database Manager** | `database.py` | Schema initialization, CRUD operations, analytics queries |
| **Database File** | `resume_analyzer.db` | SQLite persistent storage |
| **External API** | Google Gemini | LLM inference for resume analysis |

## 16.3 Data Flow

1. User uploads resume → `app.py` receives file
2. `app.py` calls `pdf_parser.py` → returns extracted text
3. `app.py` calls `database.py` → saves resume record
4. `app.py` calls `ai_analyzer.py` → sends text to Gemini API → receives JSON analysis
5. `app.py` calls `database.py` → saves analysis results
6. `app.py` renders results to user
7. Admin accesses dashboard → `database.py` provides aggregate queries
8. Admin downloads reports → `report_generator.py` creates PDF in-memory → download

---

---

# CHAPTER 17: UML DIAGRAMS

---

## 17.1 Use Case Diagram

[INSERT UML DIAGRAM HERE — USE CASE DIAGRAM]

*Fig. 17.1: Use Case Diagram*

**Actors:**
- **User (Job Seeker):** Register, Login, Upload Resume, View Analysis, Build Resume, View Dashboard
- **Admin:** Login, View Analytics, Browse Resumes, Download Reports
- **Gemini API (External System):** Analyze Resume Text

**Use Cases:**

| Actor | Use Case |
|-------|----------|
| User | Register Account |
| User | Login |
| User | Upload Resume (PDF/DOCX) |
| User | Analyze Resume with AI |
| User | View ATS Score & Results |
| User | Build New Resume |
| User | Download Generated Resume PDF |
| User | View Past Analyses (Dashboard) |
| User | Logout |
| Admin | Login (admin@gmail.com) |
| Admin | View System Analytics & Charts |
| Admin | Browse All User Resumes |
| Admin | Download 5 PDF Reports |
| Admin | Logout |
| Gemini API | Process Resume Text → Return JSON |

## 17.2 Activity Diagram — Resume Analysis Workflow

[INSERT UML DIAGRAM HERE — ACTIVITY DIAGRAM]

*Fig. 17.2: Activity Diagram for Resume Upload and Analysis*

```
[Start]
   │
   ▼
[User Logs In]
   │
   ▼
[Navigate to "Upload & Analyze"]
   │
   ▼
[Upload PDF/DOCX File]
   │
   ▼
[System Extracts Text] ──► {Text Empty?}
   │                           │ Yes
   │ No                        ▼
   │                      [Show Error]──►[End]
   ▼
[User Clicks "Analyze with AI"]
   │
   ▼
[Save Resume to DB]
   │
   ▼
[Send Text to Gemini API]
   │
   ▼
[Receive JSON Response]
   │
   ▼
{Valid JSON?}
   │ Yes              │ No
   ▼                  ▼
[Save Analysis    [Show Error]──►[End]
 to DB]
   │
   ▼
[Display Results: Score, Skills, Suggestions]
   │
   ▼
[End]
```

## 17.3 Sequence Diagram — AI Analysis Flow

[INSERT UML DIAGRAM HERE — SEQUENCE DIAGRAM]

*Fig. 17.3: Sequence Diagram for AI-Powered Resume Analysis*

```
User          app.py        pdf_parser.py    database.py    ai_analyzer.py    Gemini API
 │               │               │               │               │               │
 │──Upload File─►│               │               │               │               │
 │               │──extract_text─►               │               │               │
 │               │◄──text────────│               │               │               │
 │               │──save_resume──────────────────►               │               │
 │               │◄──resume_id───────────────────│               │               │
 │               │──analyze_resume───────────────────────────────►               │
 │               │               │               │               │──HTTP POST───►│
 │               │               │               │               │◄─JSON Response│
 │               │◄──analysis dict───────────────────────────────│               │
 │               │──save_analysis─────────────────►              │               │
 │               │◄──success──────────────────────│              │               │
 │◄──Display─────│               │               │               │               │
```

## 17.4 Class Diagram

[INSERT UML DIAGRAM HERE — CLASS DIAGRAM]

*Fig. 17.4: Class Diagram (Module-Level)*

```
┌─────────────────────┐     ┌──────────────────────┐
│     pdf_parser      │     │    ai_analyzer       │
├─────────────────────┤     ├──────────────────────┤
│ +GEMINI_API_KEY     │     │ +GEMINI_API_KEY: str │
├─────────────────────┤     ├──────────────────────┤
│ +extract_text()     │     │ +analyze_resume()    │
│ +extract_text_pdf() │     └──────────┬───────────┘
│ +extract_text_docx()│                │
└─────────┬───────────┘                │
          │                            │
          ▼                            ▼
┌─────────────────────────────────────────────────┐
│                    app.py                        │
├─────────────────────────────────────────────────┤
│ +login_register_page()                          │
│ +main_app()                                     │
│ +render_admin_dashboard()                       │
└──────────────────────┬──────────────────────────┘
                       │
          ┌────────────┼────────────┐
          ▼                         ▼
┌──────────────────┐    ┌─────────────────────┐
│   database.py    │    │ report_generator.py │
├──────────────────┤    ├─────────────────────┤
│ +DB_NAME: str    │    │ +create_report()    │
├──────────────────┤    │ +generate_resume()  │
│ +init_db()       │    └─────────────────────┘
│ +register_user() │
│ +login_user()    │
│ +save_resume()   │
│ +save_analysis() │
│ +get_user_resumes│
│ +get_analysis()  │
│ +get_all_users() │
│ +get_total_users │
│ +get_ats_scores()│
│ +get_all_skills()│
│ +get_upload_trends│
└──────────────────┘
```

---

---

# CHAPTER 18: DATABASE DESIGN

---

## 18.1 Entity-Relationship Diagram

[INSERT DATABASE SCHEMA HERE — ER DIAGRAM]

*Fig. 18.1: Entity-Relationship Diagram*

```
USERS ||──o{ RESUMES : uploads
RESUMES ||──o| ANALYSIS : has
RESUMES ||──o{ REPORTS : generates
```

**Relationships:**
- One User can upload many Resumes (1:N)
- One Resume has one Analysis record (1:1)
- One Resume can generate many Reports (1:N)

## 18.2 Table Schemas

### Table 18.1: `users` Table

| Column | Data Type | Constraints | Description |
|--------|-----------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique user identifier |
| `name` | TEXT | NOT NULL | Full name of the user |
| `email` | TEXT | UNIQUE, NOT NULL | Email address (login credential) |
| `password` | TEXT | NOT NULL | SHA-256 hashed password |
| `role` | TEXT | DEFAULT 'user' | Role: 'user' or 'admin' |

### Table 18.2: `resumes` Table

| Column | Data Type | Constraints | Description |
|--------|-----------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique resume identifier |
| `user_id` | INTEGER | NOT NULL, FK → users(id) | Owner of the resume |
| `file_name` | TEXT | NOT NULL | Original uploaded file name |
| `upload_date` | DATETIME | NOT NULL | Timestamp of upload |
| `extracted_text` | TEXT | NOT NULL | Full text extracted from resume |

### Table 18.3: `analysis` Table

| Column | Data Type | Constraints | Description |
|--------|-----------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique analysis identifier |
| `resume_id` | INTEGER | NOT NULL, FK → resumes(id) | Associated resume |
| `ats_score` | INTEGER | — | ATS compatibility score (0–100) |
| `summary` | TEXT | — | AI-generated resume summary |
| `skills` | TEXT | — | JSON array of identified skills |
| `missing_skills` | TEXT | — | JSON array of missing skills |
| `suggestions` | TEXT | — | JSON array of improvement suggestions |

### Table 18.4: `reports` Table

| Column | Data Type | Constraints | Description |
|--------|-----------|-------------|-------------|
| `id` | INTEGER | PRIMARY KEY, AUTOINCREMENT | Unique report identifier |
| `resume_id` | INTEGER | NOT NULL, FK → resumes(id) | Associated resume |
| `report_type` | TEXT | — | Type: Summary, ATS, Skills, etc. |
| `content` | TEXT | — | Report content |
| `created_at` | DATETIME | NOT NULL | Report generation timestamp |

## 18.3 SQL DDL Statements

```sql
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT DEFAULT 'user'
);

CREATE TABLE IF NOT EXISTS resumes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    file_name TEXT NOT NULL,
    upload_date DATETIME NOT NULL,
    extracted_text TEXT NOT NULL,
    FOREIGN KEY(user_id) REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS analysis (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    resume_id INTEGER NOT NULL,
    ats_score INTEGER,
    summary TEXT,
    skills TEXT,
    missing_skills TEXT,
    suggestions TEXT,
    FOREIGN KEY(resume_id) REFERENCES resumes(id)
);

CREATE TABLE IF NOT EXISTS reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    resume_id INTEGER NOT NULL,
    report_type TEXT,
    content TEXT,
    created_at DATETIME NOT NULL,
    FOREIGN KEY(resume_id) REFERENCES resumes(id)
);
```

## 18.4 Default Admin Seeding

On first initialization, the system automatically creates an admin account:
- **Email:** admin@gmail.com
- **Password:** admin (stored as SHA-256 hash)
- **Role:** admin

This ensures immediate administrative access upon deployment.

## 18.5 Data Storage Strategy

- **Skills and Missing Skills** are stored as JSON-serialized arrays (e.g., `["Python", "Java", "SQL"]`) using `json.dumps()` and deserialized with `json.loads()`.
- **Extracted Text** is stored as raw TEXT to enable re-analysis without re-uploading.
- **Passwords** are one-way hashed using SHA-256; plaintext passwords are never stored.

---

*End of Part 2 — Continued in Part 3*
