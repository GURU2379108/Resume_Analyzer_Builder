# AI RESUME ANALYZER AND RESUME BUILDER

## Professional Project Documentation & Technical Report

---

---

# CHAPTER 1: COVER PAGE

---

**[INSTITUTION NAME]**

**[DEPARTMENT OF COMPUTER SCIENCE / INFORMATION TECHNOLOGY]**

---

### A PROJECT REPORT ON

# AI Resume Analyzer and Resume Builder

**An Intelligent, AI-Powered ATS-Compliant Resume Analysis and Generation Platform**

---

*Submitted in partial fulfillment of the requirements for the award of the degree of*

**Bachelor of Technology / Bachelor of Engineering**

*in*

**Computer Science and Engineering / Information Technology**

---

**Submitted By:**

| Roll No. | Name |
|----------|------|
| [ROLL NUMBER] | [STUDENT NAME] |

**Under the Guidance of:**

**[GUIDE NAME]**, *[Designation], Department of [Department Name]*

**Academic Year: 2025–2026**

---

---

# CHAPTER 2: CERTIFICATE

---

**[INSTITUTION NAME]**

**DEPARTMENT OF [DEPARTMENT NAME]**

### CERTIFICATE

This is to certify that the project report entitled **"AI Resume Analyzer and Resume Builder"** submitted by **[Student Name]** bearing Roll No. **[Roll Number]** is a bonafide record of the work carried out under my supervision and guidance during the academic year **2025–2026** in partial fulfillment of the requirements for the award of the degree of **Bachelor of Technology** in **Computer Science and Engineering** from **[University Name]**.

The work embodied in this project report has not been submitted for the award of any other degree or diploma.

| | |
|---|---|
| **Internal Guide** | **Head of Department** |
| [Guide Name] | [HOD Name] |
| [Designation] | [Designation] |
| Date: ____________ | Date: ____________ |

**External Examiner:**

Name: ___________________________

Signature: ___________________________

Date: ___________________________

---

---

# CHAPTER 3: DECLARATION

---

### DECLARATION

I/We hereby declare that the project entitled **"AI Resume Analyzer and Resume Builder"** submitted to the **[University Name]** in partial fulfillment of the requirement for the award of the degree of **Bachelor of Technology** in **Computer Science and Engineering** is a record of original work done by me/us under the supervision of **[Guide Name]**, **[Designation]**, Department of **[Department Name]**, **[Institution Name]**.

The results embodied in this project report have not been submitted to any other University or Institute for the award of any degree or diploma.

| Name | Roll No. | Signature |
|------|----------|-----------|
| [Student Name] | [Roll No.] | _____________ |

**Place:** [City Name] | **Date:** [Date]

---

---

# CHAPTER 4: ACKNOWLEDGMENT

---

I would like to express my sincere gratitude to all those who contributed to the successful completion of this project.

First and foremost, I extend my heartfelt thanks to my project guide, **[Guide Name]**, **[Designation]**, Department of **[Department Name]**, **[Institution Name]**, for their invaluable guidance, continuous encouragement, and constructive criticism throughout the development of this project.

I am deeply grateful to **[HOD Name]**, Head of the Department of **[Department Name]**, for providing the necessary infrastructure and academic environment.

I wish to acknowledge the support of **[Principal Name]**, Principal of **[Institution Name]**, for fostering a culture of innovation and technical excellence.

Special thanks to **Google** for providing access to the **Gemini Generative AI API**, which served as the core intelligence engine for the resume analysis functionality of this application.

Finally, I express my gratitude to my family, friends, and fellow students for their unwavering moral support throughout the duration of this project.

**[Student Name]** | **[Date]**

---

---

# CHAPTER 5: ABSTRACT

---

The contemporary job market is characterized by an overwhelming volume of applications, with organizations increasingly relying on **Applicant Tracking Systems (ATS)** to filter and rank candidates before human review. Studies indicate that over **75% of resumes are rejected by ATS software** before reaching a human recruiter, primarily due to formatting issues, missing keywords, and suboptimal content structuring.

This project presents the design, development, and implementation of the **"AI Resume Analyzer and Resume Builder"** — an intelligent, web-based SaaS platform that leverages **Google's Gemini 2.5 Flash Large Language Model (LLM)** to provide automated, AI-driven resume evaluation, skill gap analysis, and ATS-compliant resume generation.

The system accepts resumes in **PDF and DOCX** formats, extracts textual content using a dual-parser architecture (PyPDF2 with pdfplumber fallback), and transmits the extracted text to the Gemini API via a structured prompt-engineering pipeline. The AI engine returns a comprehensive analysis comprising an **ATS Compatibility Score (0–100)**, a professional summary, identified skills, missing skills, keyword optimization suggestions, and improvement recommendations — all in structured JSON format.

The platform implements **Role-Based Access Control (RBAC)** with two distinct user personas: **End Users** (job seekers) who upload, analyze, and build resumes; and **Administrators** who access analytics dashboards and download **five distinct PDF analytical reports** per resume.

The system is architected using a **modular, layered design pattern** with Python, **Streamlit**, **SQLite**, and **ReportLab**. The project demonstrates practical application of Generative AI, NLP, Prompt Engineering, and modern web development principles.

**Keywords:** ATS, Resume Analysis, Generative AI, Google Gemini, NLP, Prompt Engineering, Streamlit, Python, SQLite, RBAC, PDF Generation, Skill Gap Analysis.

---

---

# CHAPTER 6: TABLE OF CONTENTS

---

| Chapter | Title | Page No. |
|---------|-------|----------|
| 1 | Cover Page | i |
| 2 | Certificate | ii |
| 3 | Declaration | iii |
| 4 | Acknowledgment | iv |
| 5 | Abstract | v |
| 6 | Table of Contents | vi–vii |
| 7 | Introduction | 1 |
| 8 | Problem Statement | 5 |
| 9 | Objectives | 7 |
| 10 | Scope of the Project | 9 |
| 11 | Literature Survey | 11 |
| 12 | Existing System | 14 |
| 13 | Proposed System | 16 |
| 14 | Feasibility Study | 18 |
| 15 | Software & Hardware Requirements | 20 |
| 16 | System Architecture | 22 |
| 17 | UML Diagrams | 25 |
| 18 | Database Design | 29 |
| 19 | API Design | 32 |
| 20 | Module Description | 35 |
| 21 | Algorithms and AI Logic | 39 |
| 22 | Workflow Explanation | 42 |
| 23 | Implementation Details | 44 |
| 24 | Screenshots Section | 48 |
| 25 | Testing and Test Cases | 50 |
| 26 | Results and Discussion | 54 |
| 27 | Advantages | 56 |
| 28 | Limitations | 57 |
| 29 | Future Enhancements | 58 |
| 30 | Conclusion | 60 |
| 31 | References | 61 |
| 32 | Appendix | 63 |

**List of Figures**

| Figure | Title | Page |
|--------|-------|------|
| Fig. 16.1 | High-Level System Architecture | 22 |
| Fig. 16.2 | Three-Tier Architecture View | 23 |
| Fig. 17.1 | Use Case Diagram | 25 |
| Fig. 17.2 | Activity Diagram | 26 |
| Fig. 17.3 | Sequence Diagram | 27 |
| Fig. 17.4 | Class Diagram | 28 |
| Fig. 18.1 | ER Diagram | 29 |
| Fig. 22.1 | DFD Level 0 | 42 |
| Fig. 22.2 | DFD Level 1 | 43 |

**List of Tables**

| Table | Title | Page |
|-------|-------|------|
| Table 15.1 | Software Requirements | 20 |
| Table 15.2 | Hardware Requirements | 21 |
| Table 18.1–18.4 | Database Schema Tables | 30–31 |
| Table 19.1 | Internal API Reference | 32 |
| Table 25.1–25.3 | Test Case Tables | 50–53 |

---

---

# CHAPTER 7: INTRODUCTION

---

## 7.1 Overview

The **AI Resume Analyzer and Resume Builder** is a comprehensive, web-based application designed to bridge the gap between job seekers and the automated screening systems employed by modern recruiters. In today's technology-driven hiring landscape, **Applicant Tracking Systems (ATS)** serve as the first line of evaluation, parsing and scoring resumes based on keyword relevance, structural formatting, and content completeness.

This project addresses a critical pain point: the lack of transparency in how ATS systems evaluate resumes. By leveraging **Google's Gemini 2.5 Flash** — a state-of-the-art generative AI model — this platform provides instant, intelligent feedback including a quantitative ATS score, skill gap analysis, and actionable recommendations.

The application is built using **Python** and **Streamlit**, employing **SQLite** for persistent storage and **ReportLab** for dynamic PDF generation. The system implements **Role-Based Access Control (RBAC)** with User and Admin roles.

## 7.2 Motivation

1. **The ATS Barrier:** ~98.8% of Fortune 500 companies use ATS software; 75% of qualified applicants are rejected before human review.
2. **Lack of Affordable Tools:** Premium services charge $49–$149/month, inaccessible to students.
3. **Advent of Generative AI:** LLMs like Gemini enable building intelligent analysis applications at minimal cost.
4. **Educational Value:** Demonstrates full-stack development, AI integration, prompt engineering, and database design.
5. **Real-World Applicability:** Direct, tangible utility for job seekers.

## 7.3 Technology Stack

| Technology | Role | Justification |
|------------|------|---------------|
| **Python 3.10+** | Core Language | Industry-standard for AI/ML; extensive library ecosystem |
| **Streamlit** | Web Framework | Rapid development; built-in data app widgets |
| **SQLite** | Database | Serverless; zero-configuration; file-based |
| **Google Gemini 2.5 Flash** | Generative AI | High-speed inference; strong JSON output; free tier |
| **PyPDF2** | Primary PDF Parser | Lightweight; fast text extraction |
| **pdfplumber** | Fallback PDF Parser | Handles complex layouts |
| **python-docx** | DOCX Parser | Reliable Word document extraction |
| **ReportLab** | PDF Generation | Programmatic PDF creation |
| **Pandas** | Data Manipulation | DataFrame operations for analytics |
| **Matplotlib** | Visualization | Charts for Admin dashboard |
| **hashlib (SHA-256)** | Password Hashing | Cryptographic credential storage |

---

---

# CHAPTER 8: PROBLEM STATEMENT

---

## 8.1 Problem Definition

Over 98% of Fortune 500 companies employ ATS to automatically screen resumes. The fundamental problem is **asymmetric information**: job seekers do not have access to evaluation criteria that ATS systems use.

### 8.2 Specific Problem Areas

1. **High Rejection Rates:** ~75% of resumes eliminated by ATS before reaching a recruiter.
2. **Formatting Incompatibility:** Creative templates with tables, graphics that ATS cannot parse.
3. **Keyword Deficiency:** Missing industry-standard keywords and action verbs.
4. **Lack of Feedback:** No mechanism to understand why applications are rejected.
5. **Expensive Solutions:** Commercial tools charge $49–$149/month.
6. **No Integrated Building:** Most tools only critique but don't help build optimized resumes.

### 8.3 Formal Problem Statement

> *"To design and develop an AI-powered web application that leverages Large Language Models to automatically analyze uploaded resumes against ATS standards, provide quantitative scoring, qualitative feedback, skill gap identification, and actionable improvement recommendations, while also offering an integrated ATS-compliant resume builder within a role-based, secure, and analytically-driven platform."*

---

---

# CHAPTER 9: OBJECTIVES

---

## 9.1 Primary Objectives

1. **Develop an intelligent resume analysis engine** leveraging Gemini 2.5 Flash LLM to generate ATS Compatibility Scores (0–100).
2. **Implement automated skill extraction and gap analysis** identifying present and missing skills.
3. **Provide actionable, AI-generated recommendations** for keyword optimization and structural improvement.
4. **Build an integrated ATS-friendly Resume Builder** generating clean, formatted PDF resumes.
5. **Implement secure role-based authentication** distinguishing between users and administrators.

## 9.2 Secondary Objectives

6. **Design an Admin Dashboard** with real-time analytics, visualizations, and five categories of downloadable reports.
7. **Implement robust document parsing** with dual-parser fallback for PDF and DOCX.
8. **Create a persistent storage layer** using SQLite for historical tracking and reporting.
9. **Demonstrate Prompt Engineering** for structured JSON LLM output.
10. **Produce a modular, maintainable codebase** following separation of concerns.

---

---

# CHAPTER 10: SCOPE OF THE PROJECT

---

## 10.1 In-Scope Features

**User Management:** Registration, login, SHA-256 hashing, session management, RBAC, default admin seeding.

**Resume Parsing:** PDF (PyPDF2 + pdfplumber fallback), DOCX, 50-char quality threshold.

**AI Analysis:** Gemini 2.5 Flash integration, structured prompts, ATS score, summary, skills, missing skills, suggestions.

**Resume Builder:** Structured form, ReportLab PDF generation, ATS-optimized formatting, instant download.

**User Dashboard:** Historical resume list, past analysis retrieval, ATS score visualization.

**Admin Dashboard:** Aggregate metrics, Top 10 Skills chart, ATS Score Distribution pie chart, Upload Trends line chart, five downloadable PDF reports.

## 10.2 Out-of-Scope

- Job matching/recommendation engine
- External job portal integrations
- Multi-language support
- Template library or visual editor
- Cloud deployment
- Mobile-native application
- OCR for image-based PDFs
- Payment gateway

## 10.3 Target Audience

| Category | Description |
|----------|-------------|
| Job Seekers | Optimize resumes for ATS compatibility |
| Fresh Graduates | Limited resume-writing experience |
| Career Changers | Align resumes with new industry keywords |
| Career Counselors | Batch analysis via admin panel |
| Placement Cells | Institutional deployment for students |

---

---

# CHAPTER 11: LITERATURE SURVEY

---

## 11.1 Background on ATS

ATS platforms (Taleo, Greenhouse, Workday, iCIMS) perform resume parsing, keyword matching, candidate ranking, and compliance tracking. Per **Cappelli (2019)**, *Harvard Business Review*, ATS systems frequently filter qualified candidates who don't optimize for machine parsing.

## 11.2 Existing Research

| Sr. | Author(s) & Year | Focus | Key Findings |
|-----|-------------------|-------|--------------|
| 1 | Roy et al. (2020) | NLP Resume Parser | Rule-based NER, 82% accuracy |
| 2 | Khurana et al. (2021) | ML Resume Screening | TF-IDF + SVM, 78% precision |
| 3 | Chen & Liu (2022) | DL Resume Matcher | BERT embeddings for semantic similarity |
| 4 | Patel et al. (2023) | GPT Resume Feedback | GPT-3.5 for qualitative suggestions |
| 5 | Zhang & Williams (2024) | LLM ATS Simulation | GPT-4 scoring correlates 0.87 with human recruiters |

## 11.3 NLP Foundations

- **Tokenization:** Breaking text into words/sentences
- **Named Entity Recognition:** Identifying names, organizations, skills, dates
- **Keyword Extraction:** TF-IDF, RAKE, YAKE algorithms
- **Semantic Similarity:** Word2Vec, BERT, Sentence Transformers

## 11.4 LLMs in Employment Tech

Google Gemini 2.5 Flash offers: high-speed inference (~1–3s), strong JSON output, free tier, 1M token context window.

## 11.5 Comparison with Commercial Tools

| Feature | Jobscan | TopResume | Resume Worded | **Our System** |
|---------|---------|-----------|---------------|----------------|
| ATS Score | ✅ | ❌ | ✅ | ✅ |
| Skill Gap Analysis | ✅ | ❌ | ✅ | ✅ |
| AI Suggestions | ❌ | ✅ (Human) | ✅ | ✅ |
| Resume Builder | ❌ | ❌ | ❌ | ✅ |
| Admin Analytics | ❌ | ❌ | ❌ | ✅ |
| PDF Reports | ❌ | ✅ (Paid) | ❌ | ✅ |
| Role-Based Access | ❌ | ❌ | ❌ | ✅ |
| Cost | $49/mo | $149 | $29/mo | **Free** |

## 11.6 Research Gap

1. No integrated platform combines AI analysis, gap detection, resume building, and admin analytics.
2. LLM-based resume analysis remains proprietary and paywalled.
3. Prompt engineering for structured resume analysis output is under-documented.
4. Role-based analytics for institutional deployment is unaddressed.

---

*End of Part 1 — Continued in Part 2*
