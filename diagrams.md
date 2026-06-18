# Diagrams for Role-Based AI Resume Analyzer

## 1. Flowchart
Login → Role Check → User/Admin Flow

```mermaid
graph TD
    A[User/Admin Login] --> B{Check Role}
    B -- "Role == 'user'" --> C[User Dashboard]
    B -- "Role == 'admin'" --> D[Admin Dashboard]
    
    C --> E[Upload & Analyze Resume]
    C --> F[Build Resume PDF]
    C --> G[View Past Results]
    E -.-> |Cannot Download| H[View Only Analysis]
    
    D --> I[View System Analytics & Charts]
    D --> J[Select Any User's Resume]
    J --> K[Download 5 Detailed Reports]
```

## 2. ER Diagram
Users → Resumes → Analysis → Reports

```mermaid
erDiagram
    USERS ||--o{ RESUMES : uploads
    RESUMES ||--o| ANALYSIS : has
    RESUMES ||--o{ REPORTS : generates
    
    USERS {
        int id PK
        string name
        string email
        string password
        string role
    }
    
    RESUMES {
        int id PK
        int user_id FK
        string file_name
        datetime upload_date
        text extracted_text
    }
    
    ANALYSIS {
        int id PK
        int resume_id FK
        int ats_score
        text summary
        text skills
        text missing_skills
        text suggestions
    }
    
    REPORTS {
        int id PK
        int resume_id FK
        string report_type
        text content
        datetime created_at
    }
```

## 3. Data Flow Diagram (DFD)

### Level 0 DFD (Context Diagram)
```mermaid
graph LR
    User([User]) -- "Uploads Resume & Credentials" --> System[AI Resume Analyzer System]
    System -- "Displays Dashboard & Resume Builder" --> User
    Admin([Admin]) -- "Credentials" --> System
    System -- "Analytics & 5 Reports" --> Admin
    System -- "Sends Text" --> API[Gemini API]
    API -- "Returns Analysis" --> System
```

### Level 1 DFD
```mermaid
graph TD
    U([User]) --> |Credentials| P1(1.0 Auth & Role Check)
    A([Admin]) --> |Credentials| P1
    P1 --> |Verify| DB1[(Users DB)]
    
    U --> |Resume File| P2(2.0 Upload & Parse)
    P2 --> |Raw Text| DB2[(Resumes DB)]
    
    P2 --> |Extracted Text| P3(3.0 AI Analysis)
    P3 --> |Prompt & Text| API[Gemini API]
    API --> |JSON Response| P3
    P3 --> |Structured Data| DB3[(Analysis DB)]
    
    DB3 --> |View Data| P4(4.0 User Dashboard)
    P4 --> U
    
    DB1 --> |Stats| P5(5.0 Admin Analytics)
    DB2 --> |Stats| P5
    DB3 --> |Scores & Skills| P5
    P5 --> |Charts| A
    
    DB3 --> |Detailed Analysis| P6(6.0 Report Generator)
    P6 --> |5 PDF Reports| A
```

### Level 2 DFD (For Admin Analytics - Process 5.0)
```mermaid
graph TD
    DB1[(Users DB)] --> P5_1(5.1 Aggregate Users)
    DB2[(Resumes DB)] --> P5_2(5.2 Count Resumes & Trends)
    DB3[(Analysis DB)] --> P5_3(5.3 Avg ATS & Extract Skills)
    P5_1 --> P5_4(5.4 Render Dashboard)
    P5_2 --> P5_4
    P5_3 --> P5_4
    P5_4 --> |Matplotlib & Streamlit Charts| Admin([Admin])
```
