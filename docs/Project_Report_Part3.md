# CHAPTER 19: API DESIGN

---

## 19.1 Architecture Note

The AI Resume Analyzer uses an **internal function-based API architecture** rather than RESTful HTTP endpoints. Streamlit applications operate as single-process Python applications where the UI layer directly invokes backend functions. External communication occurs only with the Google Gemini API via the `google-generativeai` SDK.

## 19.2 Internal API Function Reference

**Table 19.1: Complete Internal API Reference**

### 19.2.1 Authentication Functions (`database.py`)

| Function | Parameters | Return Type | Description |
|----------|-----------|-------------|-------------|
| `init_db()` | None | None | Creates all tables; seeds default admin account |
| `hash_password(password)` | `password: str` | `str` | Returns SHA-256 hex digest of the input password |
| `register_user(name, email, password)` | `name: str, email: str, password: str` | `bool` | Inserts new user; returns `True` on success, `False` if email exists |
| `login_user(email, password)` | `email: str, password: str` | `tuple or None` | Returns `(id, name, email, role)` on success; `None` on failure |

### 19.2.2 Resume Management Functions (`database.py`)

| Function | Parameters | Return Type | Description |
|----------|-----------|-------------|-------------|
| `save_resume(user_id, file_name, extracted_text)` | `user_id: int, file_name: str, extracted_text: str` | `int` | Saves resume record; returns `resume_id` |
| `get_user_resumes(user_id)` | `user_id: int` | `list[tuple]` | Returns all resumes for a user, ordered by date DESC |
| `get_all_resumes_admin()` | None | `list[tuple]` | Returns all resumes with user info (JOIN query) |

### 19.2.3 Analysis Functions (`database.py` + `ai_analyzer.py`)

| Function | Parameters | Return Type | Description |
|----------|-----------|-------------|-------------|
| `analyze_resume(resume_text)` | `resume_text: str` | `dict or None` | Sends text to Gemini API; returns parsed JSON dict |
| `save_analysis(resume_id, ats_score, summary, skills, missing_skills, suggestions)` | Mixed types | None | Persists AI analysis results to database |
| `get_analysis(resume_id)` | `resume_id: int` | `tuple or None` | Retrieves analysis record for a resume |

### 19.2.4 Analytics Functions (`database.py`)

| Function | Parameters | Return Type | Description |
|----------|-----------|-------------|-------------|
| `get_total_users()` | None | `int` | Count of users with role='user' |
| `get_total_resumes()` | None | `int` | Total count of uploaded resumes |
| `get_average_ats_score()` | None | `float` | Average ATS score across all analyses |
| `get_all_skills()` | None | `list[str]` | All skills JSON strings from analysis table |
| `get_ats_scores()` | None | `list[int]` | All ATS scores for distribution analysis |
| `get_upload_trends()` | None | `list[tuple]` | Upload counts grouped by date |

### 19.2.5 Document Processing Functions

| Function | Module | Parameters | Return Type | Description |
|----------|--------|-----------|-------------|-------------|
| `extract_text(uploaded_file)` | `pdf_parser.py` | `uploaded_file: UploadedFile` | `str` | Routes to PDF or DOCX parser based on extension |
| `extract_text_from_pdf(file_stream)` | `pdf_parser.py` | `file_stream` | `str` | PyPDF2 primary + pdfplumber fallback |
| `extract_text_from_docx(file_stream)` | `pdf_parser.py` | `file_stream` | `str` | python-docx paragraph extraction |
| `create_report(title, sections)` | `report_generator.py` | `title: str, sections: list[tuple]` | `BytesIO` | Generates PDF report in memory |
| `generate_resume_pdf(data)` | `report_generator.py` | `data: dict` | `BytesIO` | Generates ATS-friendly resume PDF |

## 19.3 External API: Google Gemini Integration

### 19.3.1 API Configuration
```python
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')
response = model.generate_content(prompt)
```

### 19.3.2 Request Format
- **Model:** `gemini-2.5-flash`
- **Input:** Structured text prompt containing resume text wrapped in delimiters
- **Expected Output:** Raw JSON string (no markdown fencing)

### 19.3.3 Response Schema

```json
{
    "summary": "string — Professional summary of the resume",
    "ats_score": "integer — Score from 0 to 100",
    "skills": ["string array — Identified skills"],
    "missing_skills": ["string array — Skills not found but recommended"],
    "keyword_optimization_suggestions": ["string array — Keyword improvements"],
    "improvement_recommendations": ["string array — Structural/content improvements"]
}
```

### 19.3.4 Error Handling
- JSON parsing failures handled with `try/except json.JSONDecodeError`
- Markdown code fences (`\`\`\`json`, `\`\`\``) automatically stripped from response
- API connectivity errors caught with general `Exception` handler
- Returns `None` on any failure, allowing the UI to display appropriate error messages

---

---

# CHAPTER 20: MODULE DESCRIPTION

---

## 20.1 Module Overview

The application is structured into **five Python modules**, each with a single, well-defined responsibility following the **Separation of Concerns** principle.

```
AI Resume Analyzer
├── app.py                 ← Presentation Layer (UI Controller)
├── database.py            ← Data Access Layer (CRUD + Analytics)
├── pdf_parser.py          ← Document Processing Layer
├── ai_analyzer.py         ← AI Integration Layer
├── report_generator.py    ← Document Generation Layer
├── resume_analyzer.db     ← SQLite Database File
└── requirements.txt       ← Dependency Manifest
```

## 20.2 Module 1: `app.py` — Main Application Controller

**Purpose:** Central controller that renders the web interface, manages routing, handles user sessions, and orchestrates calls to all other modules.

**Size:** 311 lines | **Dependencies:** All other modules

**Key Functions:**

| Function | Lines | Description |
|----------|-------|-------------|
| `login_register_page()` | 32–63 | Renders Login/Register tabs; validates credentials; sets session state |
| `main_app()` | 169–310 | Main routing logic; sidebar navigation; delegates to feature pages |
| `render_admin_dashboard()` | 65–167 | Full admin panel: metrics, charts, resume browser, report downloads |

**Key Responsibilities:**
- Session management via `st.session_state['user']`
- Role-based routing: User menu (`Upload & Analyze`, `Resume Builder`, `My Dashboard`) vs. Admin menu (`Admin Dashboard & Reports`)
- File upload handling with `st.file_uploader()`
- Analysis result display with progress bars, columns, and styled text
- Resume builder form with `st.form()` and structured input fields
- Admin analytics: 4 metric cards, 3 charts (bar, pie, line), resume browser, 5 report download buttons

## 20.3 Module 2: `database.py` — Data Access Layer

**Purpose:** Encapsulates all SQLite database operations including schema initialization, CRUD operations, and analytical aggregate queries.

**Size:** 203 lines | **Dependencies:** `sqlite3`, `hashlib`, `datetime`

**Key Design Decisions:**
- **Connection-per-function pattern:** Each function opens and closes its own connection to avoid thread-safety issues with Streamlit's re-run model
- **SHA-256 hashing:** Passwords hashed before storage; plaintext never persisted
- **Auto-seeding:** Default admin account created on first `init_db()` call
- **JSON-in-TEXT storage:** Skills and suggestions stored as JSON strings within TEXT columns for flexibility

**Analytics Functions (Admin Dashboard Data Sources):**

| Function | SQL Query | Chart Type |
|----------|-----------|------------|
| `get_total_users()` | `SELECT COUNT(*) FROM users WHERE role='user'` | Metric Card |
| `get_total_resumes()` | `SELECT COUNT(*) FROM resumes` | Metric Card |
| `get_average_ats_score()` | `SELECT AVG(ats_score) FROM analysis` | Metric Card |
| `get_all_skills()` | `SELECT skills FROM analysis` | Bar Chart (Top 10) |
| `get_ats_scores()` | `SELECT ats_score FROM analysis` | Pie Chart (Distribution) |
| `get_upload_trends()` | `SELECT date(upload_date), COUNT(*) ... GROUP BY date` | Line Chart |

## 20.4 Module 3: `pdf_parser.py` — Document Processing Layer

**Purpose:** Extracts plain text from uploaded resume files (PDF and DOCX formats) using a dual-parser architecture with automatic fallback.

**Size:** 51 lines | **Dependencies:** `PyPDF2`, `pdfplumber`, `python-docx`

**Parsing Strategy:**

```
Input File
    │
    ├── .pdf extension
    │     ├── Try PyPDF2 (primary) → extract page-by-page
    │     └── If text < 50 chars → Try pdfplumber (fallback)
    │
    ├── .docx extension
    │     └── Use python-docx → extract paragraph-by-paragraph
    │
    └── Other → Return empty string
```

**Why Dual-Parser?**
- **PyPDF2** is fast and handles standard, text-based PDFs efficiently
- **pdfplumber** handles complex layouts with tables, columns, and embedded formatting that PyPDF2 may fail to extract
- The 50-character threshold detects extraction failures (empty or near-empty results) and triggers the fallback automatically

## 20.5 Module 4: `ai_analyzer.py` — AI Integration Layer

**Purpose:** Interfaces with Google's Gemini 2.5 Flash API to perform intelligent resume analysis using structured prompt engineering.

**Size:** 53 lines | **Dependencies:** `google-generativeai`, `json`, `re`

**Prompt Engineering Strategy:**
The module uses a carefully crafted prompt that:
1. Assigns the AI a persona: "You are an expert ATS resume analyzer"
2. Provides the resume text within clear delimiters (`[RESUME TEXT START]` / `[RESUME TEXT END]`)
3. Specifies the exact JSON output schema with example values
4. Explicitly instructs against markdown formatting in the response

**Response Processing Pipeline:**
```
Gemini Raw Response
    │
    ▼
Strip markdown fences (```json, ```)
    │
    ▼
json.loads() → Python dict
    │
    ├── Success → Return dict
    └── JSONDecodeError → Log error → Return None
```

## 20.6 Module 5: `report_generator.py` — Document Generation Layer

**Purpose:** Generates professional PDF documents dynamically in-memory using the ReportLab library. Handles both analytical reports (for Admin) and ATS-friendly resumes (for Resume Builder).

**Size:** 116 lines | **Dependencies:** `reportlab`, `io`, `datetime`

**Two Core Functions:**

### `create_report(title, sections)` — Generic Report Generator
- Creates a titled PDF with date stamp
- Accepts a list of `(heading, content)` tuples
- Content can be `str` (rendered as paragraph) or `list` (rendered as bullet points)
- Used for all 5 admin report types: Summary, ATS Score, Skills Gap, Keyword Optimization, Improvements

### `generate_resume_pdf(data)` — ATS-Friendly Resume Generator
- Creates a professionally formatted resume from structured input
- **Layout:** Centered name header → contact info → sections (Summary, Skills, Experience, Projects, Education)
- **ATS Optimization:** Uses standard fonts, clean headings, no graphics/tables/columns
- **Styling:** Custom `ParagraphStyle` objects with `#2c3e50` color for headings, centered header alignment

---

---

# CHAPTER 21: ALGORITHMS AND AI LOGIC

---

## 21.1 Overview

The AI Resume Analyzer employs a combination of **deterministic algorithms** (for file parsing and data processing) and **generative AI inference** (for resume evaluation). This chapter documents the key algorithms and their pseudocode.

## 21.2 Algorithm 1: Dual-Parser Text Extraction

**Purpose:** Reliably extract text from PDF files using primary and fallback parsers.

```
ALGORITHM: DualParserExtraction
INPUT: file_stream (PDF binary stream)
OUTPUT: extracted_text (string)

BEGIN
    text ← ""

    // PRIMARY PARSER: PyPDF2
    TRY
        reader ← PyPDF2.PdfReader(file_stream)
        FOR EACH page IN reader.pages DO
            page_text ← page.extract_text()
            IF page_text IS NOT NULL THEN
                text ← text + page_text + "\n"
            END IF
        END FOR
    CATCH Exception
        LOG "PyPDF2 extraction failed"
    END TRY

    // FALLBACK: If text is insufficient (< 50 chars)
    IF LENGTH(TRIM(text)) < 50 THEN
        TRY
            file_stream.seek(0)  // Reset stream position
            pdf ← pdfplumber.open(file_stream)
            FOR EACH page IN pdf.pages DO
                page_text ← page.extract_text()
                IF page_text IS NOT NULL THEN
                    text ← text + page_text + "\n"
                END IF
            END FOR
        CATCH Exception
            LOG "pdfplumber extraction also failed"
        END TRY
    END IF

    RETURN TRIM(text)
END
```

**Time Complexity:** O(n) where n = number of pages
**Space Complexity:** O(m) where m = total text length

## 21.3 Algorithm 2: AI-Powered Resume Analysis (Prompt Engineering)

**Purpose:** Analyze resume text using LLM with structured output.

```
ALGORITHM: GeminiResumeAnalysis
INPUT: resume_text (string)
OUTPUT: analysis_dict (dictionary) or NULL

BEGIN
    // Step 1: Configure API
    genai.configure(api_key=API_KEY)
    model ← GenerativeModel("gemini-2.5-flash")

    // Step 2: Construct Structured Prompt
    prompt ← "You are an expert ATS resume analyzer.\n"
           + "Analyze the following resume:\n"
           + "[RESUME TEXT START]\n"
           + resume_text
           + "\n[RESUME TEXT END]\n"
           + "Provide analysis in JSON format with keys:\n"
           + "summary, ats_score, skills, missing_skills,\n"
           + "keyword_optimization_suggestions, improvement_recommendations"

    // Step 3: Send to LLM
    TRY
        response ← model.generate_content(prompt)
        raw_text ← response.text

        // Step 4: Clean Response
        raw_text ← REPLACE(raw_text, "```json", "")
        raw_text ← REPLACE(raw_text, "```", "")
        raw_text ← TRIM(raw_text)

        // Step 5: Parse JSON
        TRY
            analysis_dict ← json.loads(raw_text)
            RETURN analysis_dict
        CATCH JSONDecodeError
            LOG "Failed to parse AI response as JSON"
            RETURN NULL
        END TRY

    CATCH Exception
        LOG "Gemini API communication error"
        RETURN NULL
    END TRY
END
```

## 21.4 Algorithm 3: ATS Score Distribution Classification

**Purpose:** Categorize ATS scores into Low/Medium/High buckets for pie chart visualization.

```
ALGORITHM: ATSScoreDistribution
INPUT: scores[] (array of integers)
OUTPUT: [low_count, medium_count, high_count]

BEGIN
    low ← 0
    medium ← 0
    high ← 0

    FOR EACH score IN scores DO
        IF score < 50 THEN
            low ← low + 1
        ELSE IF score >= 50 AND score <= 75 THEN
            medium ← medium + 1
        ELSE IF score > 75 THEN
            high ← high + 1
        END IF
    END FOR

    RETURN [low, medium, high]
END
```

**Classification Thresholds:**
| Range | Label | Interpretation |
|-------|-------|---------------|
| 0–49 | Low | Resume needs significant improvement |
| 50–75 | Medium | Resume is acceptable but can be optimized |
| 76–100 | High | Resume is well-optimized for ATS |

## 21.5 Algorithm 4: Top-K Skill Frequency Analysis

**Purpose:** Identify the most commonly detected skills across all analyzed resumes.

```
ALGORITHM: TopKSkillAnalysis
INPUT: raw_skills[] (array of JSON strings), K (integer, default=10)
OUTPUT: top_k_skills[] (array of (skill, count) tuples)

BEGIN
    all_skills ← []

    FOR EACH json_string IN raw_skills DO
        TRY
            skill_list ← json.loads(json_string)
            FOR EACH skill IN skill_list DO
                normalized ← TITLE_CASE(TRIM(skill))
                APPEND normalized TO all_skills
            END FOR
        CATCH JSONDecodeError
            CONTINUE
        END TRY
    END FOR

    frequency_map ← Counter(all_skills)
    top_k_skills ← frequency_map.most_common(K)

    RETURN top_k_skills
END
```

## 21.6 Algorithm 5: Secure Authentication

```
ALGORITHM: SecureLogin
INPUT: email (string), password (string)
OUTPUT: user_tuple or NULL

BEGIN
    hashed ← SHA256(password.encode()).hexdigest()
    result ← SQL("SELECT id, name, email, role FROM users
                   WHERE email = ? AND password = ?", [email, hashed])

    IF result IS NOT EMPTY THEN
        RETURN result[0]  // (id, name, email, role)
    ELSE
        RETURN NULL
    END IF
END
```

---

---

# CHAPTER 22: WORKFLOW EXPLANATION

---

## 22.1 Data Flow Diagrams

### 22.1.1 Level 0 DFD (Context Diagram)

[INSERT DFD DIAGRAM HERE]

*Fig. 22.1: Level 0 DFD — Context Diagram*

```
                    Uploads Resume & Credentials
    ┌──────────┐ ────────────────────────────────► ┌───────────────────────┐
    │          │                                    │                       │
    │   User   │ ◄──────────────────────────────── │  AI Resume Analyzer   │
    │          │    Dashboard & Resume Builder      │       System          │
    └──────────┘                                    │                       │
                                                    │                       │
    ┌──────────┐    Credentials                     │                       │
    │          │ ────────────────────────────────►  │                       │
    │  Admin   │                                    │                       │
    │          │ ◄──────────────────────────────── │                       │
    └──────────┘    Analytics & 5 Reports           └───────────┬───────────┘
                                                                │
                                                    Sends Text  │  Returns JSON
                                                                ▼
                                                    ┌───────────────────────┐
                                                    │   Google Gemini API   │
                                                    └───────────────────────┘
```

### 22.1.2 Level 1 DFD

[INSERT DFD DIAGRAM HERE]

*Fig. 22.2: Level 1 DFD*

```
User ──► [1.0 Auth & Role Check] ──► Users DB
User ──► [2.0 Upload & Parse] ──► Resumes DB
         [2.0] ──► [3.0 AI Analysis] ──► Gemini API
         [3.0] ──► Analysis DB
         Analysis DB ──► [4.0 User Dashboard] ──► User
         Users DB + Resumes DB + Analysis DB ──► [5.0 Admin Analytics] ──► Admin
         Analysis DB ──► [6.0 Report Generator] ──► Admin (5 PDFs)
```

## 22.2 Workflow 1: User Registration and Login

```
1. User navigates to application URL (http://localhost:8501)
2. System displays Login/Register tabs
3. [Registration Path]
   a. User fills name, email, password → clicks Register
   b. System calls register_user() → hashes password → INSERT INTO users
   c. If email unique → success message; else → error "Email exists"
4. [Login Path]
   a. User enters email, password → clicks Login
   b. System calls login_user() → hashes input → SELECT with WHERE clause
   c. If match found → store user tuple in session_state → redirect to main app
   d. If no match → display "Invalid credentials"
5. System checks user[3] (role field)
   → 'user' → show User menu
   → 'admin' → show Admin menu
```

## 22.3 Workflow 2: Resume Upload and AI Analysis

```
1. User navigates to "Upload & Analyze" page
2. User uploads PDF or DOCX file via file uploader widget
3. System calls extract_text(uploaded_file)
   → Routes to extract_text_from_pdf() or extract_text_from_docx()
   → PyPDF2 attempts extraction; if < 50 chars → pdfplumber fallback
4. If extracted text is empty → display error; STOP
5. User clicks "Analyze with AI 🧠"
6. System calls save_resume() → INSERT resume record → get resume_id
7. System calls analyze_resume(text)
   a. Constructs prompt with persona + resume text + JSON schema
   b. Sends to Gemini 2.5 Flash via generate_content()
   c. Strips markdown fences from response
   d. Parses JSON → returns dict
8. If analysis successful:
   a. Calls save_analysis() → INSERT analysis record
   b. Stores analysis in session_state
   c. Triggers st.rerun() to refresh page
   d. Displays: ATS Score (progress bar), Summary, Skills, Missing Skills, Suggestions
9. If analysis failed → display error message
```

## 22.4 Workflow 3: Resume Builder

```
1. User navigates to "Resume Builder" page
2. System displays structured form with fields:
   - Name, Email, Phone, LinkedIn (2-column layout)
   - Summary, Skills, Experience, Projects, Education (text areas)
3. User fills form → clicks "Generate Resume"
4. Validation: Name and Email required
5. System calls generate_resume_pdf(data)
   a. Creates BytesIO buffer
   b. Builds ReportLab SimpleDocTemplate with letter page size
   c. Adds: centered name → contact info → sections with styled headings
   d. doc.build(Story) → renders PDF to buffer
6. System displays download button → user downloads PDF
```

## 22.5 Workflow 4: Admin Dashboard and Reports

```
1. Admin logs in with admin@gmail.com credentials
2. System renders Admin Dashboard with:
   a. 4 Metric Cards: Total Users, Total Resumes, Avg ATS Score, Top Skill
   b. 3 Charts:
      - Bar Chart: Top 10 Skills (Counter.most_common(10))
      - Pie Chart: ATS Score Distribution (Low/Medium/High)
      - Line Chart: Upload Trends over time (GROUP BY date)
3. Resume Browser: Displays all resumes with user info (JOIN query)
4. Admin selects a resume from dropdown
5. System fetches analysis for selected resume
6. If analysis exists → displays 5 download buttons:
   - Summary Report → create_report("Summary", [(heading, text)])
   - ATS Score Report → create_report("ATS Score", [(heading, score_text)])
   - Skills Gap Report → create_report("Skills Gap", [(found, list), (missing, list)])
   - Keyword Optimization → create_report("Keyword Opt", [(heading, suggestions)])
   - Improvements → create_report("Improvements", [(heading, suggestions)])
7. Each button generates PDF in-memory and offers browser download
```

---

*End of Part 3 — Continued in Part 4*
