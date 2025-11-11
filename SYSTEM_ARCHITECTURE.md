# System Architecture Diagram

## High-Level Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│                         USER BROWSER                              │
│                   (Windows, Mac, Linux)                           │
│                                                                   │
│  ┌────────────────────────────────────────────────────────────┐  │
│  │                   FRONTEND (HTML/CSS/JS)                   │  │
│  │                                                            │  │
│  │  ┌─────────────────────────────────────────────────────┐  │  │
│  │  │           index.html                               │  │  │
│  │  │  ┌──────────────┐  ┌──────────────┐               │  │  │
│  │  │  │ Upload Tab   │  │ Filter Tab   │               │  │  │
│  │  │  ├──────────────┤  ├──────────────┤               │  │  │
│  │  │  │ Dropzone     │  │ Search Box   │               │  │  │
│  │  │  │ File Browse  │  │ Results List │               │  │  │
│  │  │  │ Upload Btn   │  │ Export Btns  │               │  │  │
│  │  │  └──────────────┘  └──────────────┘               │  │  │
│  │  │  ↑        ↑         ↑        ↑                   │  │  │
│  │  │  └────────┴─────────┴────────┘                   │  │  │
│  │  │      styles.css (2000+ lines)                    │  │  │
│  │  │      script.js (550+ lines)                      │  │  │
│  │  └─────────────────────────────────────────────────┘  │  │
│  │                   ↓ HTTP/JSON ↓                       │  │
│  └────────────────────────────────────────────────────────┘  │
└──────────────────────┬─────────────────────────────────────────┘
                       │ REST API Calls
                       │ http://localhost:5000/api/*
                       │
┌──────────────────────▼─────────────────────────────────────────┐
│                  FLASK BACKEND (Python)                         │
│            Running on http://localhost:5000                    │
│                                                                 │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ app.py (Application Factory)                          │   │
│  └────────────────────────────────────────────────────────┘   │
│                       ↓                                        │
│  ┌────────────────────────────────────────────────────────┐   │
│  │ routes.py (10 API Endpoints)                          │   │
│  │                                                        │   │
│  │ POST   /api/upload             → parsers.py           │   │
│  │ GET    /api/search             → DB Query             │   │
│  │ GET    /api/resumes            → DB Query             │   │
│  │ GET    /api/resume/<id>        → DB Query             │   │
│  │ DELETE /api/resume/<id>        → DB Delete            │   │
│  │ DELETE /api/clear-all          → DB Delete All        │   │
│  │ GET    /api/download/json      → File Generate        │   │
│  │ GET    /api/download/csv       → File Generate        │   │
│  │ GET    /api/stats              → DB Query             │   │
│  │ Error Handlers                 → 404, 500, 413        │   │
│  └────────────────────────────────────────────────────────┘   │
│            ↓              ↓              ↓                     │
│  ┌───────────────┐ ┌────────────────┐ ┌──────────────┐       │
│  │ parsers.py    │ │ models.py      │ │ config.py    │       │
│  ├───────────────┤ ├────────────────┤ ├──────────────┤       │
│  │ ResumeParser  │ │ Resume Model   │ │ Settings:    │       │
│  │ _extract_pdf()│ │ SearchQuery M. │ │ - DB URI     │       │
│  │ _extract_docx│ │ SkillCategory M│ │ - Upload cfg │       │
│  │ _extract_txt()│ │ to_dict()      │ │ - Limits     │       │
│  │ _extract_*() │ │                │ │ - CORS       │       │
│  │ calc_match() │ │                │ │              │       │
│  └───────────────┘ └────────────────┘ └──────────────┘       │
│                       ↓ SQL Commands ↓                         │
└──────────────────────┬────────────────────────────────────────┘
                       │
┌──────────────────────▼────────────────────────────────────────┐
│         MYSQL DATABASE (resume_parser)                        │
│                                                               │
│  ┌────────────────────────────────────────────────────────┐  │
│  │ resumes Table                                          │  │
│  │ ┌──────────────────────────────────────────────────┐  │  │
│  │ │ id | filename | email | skills | match_score   │  │  │
│  │ │ ... (JSON columns for skills, experience, etc)  │  │  │
│  │ │ FULLTEXT INDEX on full_text                    │  │  │
│  │ │ INDEX on email, skills, match_score            │  │  │
│  │ └──────────────────────────────────────────────────┘  │  │
│  │                                                        │  │
│  │ ┌────────────────────────────────────────────────────┐  │
│  │ │ search_queries Table   │ users Table              │  │
│  │ ├────────────────────────┼──────────────────────────┤  │
│  │ │ id | query | results   │ id | username | email   │  │
│  │ │ count | searched_at    │ password_hash | created │  │
│  │ │                        │                        │  │
│  │ └────────────────────────┴──────────────────────────┘  │
│  │                                                        │  │
│  │ ┌────────────────────────────────────────────────────┐  │
│  │ │ skill_categories Table                             │  │
│  │ │ ┌──────────────────────────────────────────────┐  │  │
│  │ │ │ id | category_name | keywords (JSON)       │  │  │
│  │ │ │ Backend: [python, java, flask, ...]        │  │  │
│  │ │ │ Frontend: [javascript, react, angular, ...]│  │  │
│  │ │ │ Mobile: [ios, android, swift, ...]         │  │  │
│  │ │ └──────────────────────────────────────────────┘  │  │
│  │                                                        │  │
│  └────────────────────────────────────────────────────────┘  │
│                                                               │
│  File Storage:                                               │
│  └─ backend/uploads/  (Resume files stored temporarily)     │
│                                                               │
└──────────────────────────────────────────────────────────────┘
```

---

## Data Flow Diagram

### Resume Upload Flow

```
User                Browser              Backend              Database
 │                   │                    │                    │
 │ 1. Select Files   │                    │                    │
 ├──────────────────▶│                    │                    │
 │                   │ 2. Drag & Drop     │                    │
 │                   │ Validation         │                    │
 │                   ├─ File Type OK?     │                    │
 │                   ├─ File Size OK?     │                    │
 │                   │                    │                    │
 │                   │ 3. Upload File     │                    │
 │                   ├───────────────────▶│                    │
 │                   │                    │ 4. Save File       │
 │                   │                    ├─ uploads/          │
 │                   │                    │                    │
 │                   │                    │ 5. Parse Resume    │
 │                   │                    ├─ Extract Text     │
 │                   │                    ├─ Get Email         │
 │                   │                    ├─ Get Phone         │
 │                   │                    ├─ Get Location      │
 │                   │                    ├─ Extract Skills    │
 │                   │                    ├─ Get Experience    │
 │                   │                    ├─ Get Education     │
 │                   │                    │                    │
 │                   │                    │ 6. Store in DB     │
 │                   │                    ├───────────────────▶│
 │                   │                    │                    │ INSERT
 │                   │                    │◀───────────────────┤
 │                   │                    │ (Resume ID)        │
 │                   │ 7. Success JSON    │                    │
 │                   │◀───────────────────┤                    │
 │ 8. Show Success   │                    │                    │
 │◀──────────────────┤                    │                    │
```

### Search Flow

```
User                Browser              Backend              Database
 │                   │                    │                    │
 │ 1. Type Keywords  │                    │                    │
 ├──────────────────▶│                    │                    │
 │                   │ 2. Click Search    │                    │
 │                   ├───────────────────▶│                    │
 │                   │                    │ 3. Query DB        │
 │                   │                    ├───────────────────▶│
 │                   │                    │                    │ SELECT *
 │                   │                    │◀───────────────────┤
 │                   │                    │ (All Resumes)      │
 │                   │                    │                    │
 │                   │                    │ 4. Calculate Scores│
 │                   │                    ├─ Match Keywords    │
 │                   │                    ├─ Search Full Text  │
 │                   │                    ├─ Rank Results      │
 │                   │                    │                    │
 │                   │                    │ 5. Update Scores   │
 │                   │                    ├───────────────────▶│
 │                   │                    │                    │ UPDATE
 │                   │                    │◀───────────────────┤
 │                   │ 6. JSON Results    │                    │
 │                   │◀───────────────────┤                    │
 │ 7. Display Results│                    │                    │
 │◀──────────────────┤                    │                    │
 │ 8. Sort by Score  │                    │                    │
 ├──────────────────▶│                    │                    │
```

---

## Component Interaction

```
┌─────────────────────────────────────────────────────────┐
│                    index.html                           │
│                  (Page Structure)                       │
└────────────────────┬────────────────────────────────────┘
                     │
          ┌──────────┴──────────┐
          │                     │
          ▼                     ▼
    ┌──────────────┐    ┌──────────────┐
    │ styles.css   │    │ script.js    │
    │              │    │              │
    │ 2000+ lines  │    │ 550+ lines   │
    │ Styling      │    │ Interactions │
    │ Animations   │    │ API Calls    │
    │ Responsive   │    │ DOM Updates  │
    └──────────────┘    └────────┬─────┘
                                 │
                    ┌────────────┴────────────┐
                    │                         │
                    ▼                         ▼
            ┌─────────────────┐      ┌─────────────────┐
            │  Fetch API      │      │   Upload Handler│
            │  /api/upload    │      │   /api/search   │
            │  /api/search    │      │   /api/download │
            │  /api/resumes   │      └─────────────────┘
            │  /api/resume/:id│
            │  /api/delete    │
            └────────┬────────┘
                     │
        ┌────────────┴────────────┐
        │                         │
        ▼                         ▼
    ┌──────────────┐      ┌──────────────┐
    │ routes.py    │      │ parsers.py   │
    │ (API Layer)  │      │ (Logic Layer)│
    │ 10 Routes    │      │ PDF/DOCX/TXT │
    │ JSON Response│      │ Extraction   │
    └────────┬─────┘      └────────┬─────┘
             │                     │
             └──────────┬──────────┘
                        │
          ┌─────────────┴─────────────┐
          │                           │
          ▼                           ▼
    ┌──────────────┐      ┌──────────────┐
    │ models.py    │      │ config.py    │
    │ (ORM Models) │      │ (Settings)   │
    │ Resume       │      │ DB Config    │
    │ SearchQuery  │      │ Upload Cfg   │
    │ SkillCategory│      └──────────────┘
    └────────┬─────┘
             │
             ▼
    ┌──────────────┐
    │  MySQL DB    │
    │ (Data Layer) │
    │              │
    │ resumes      │
    │ queries      │
    │ users        │
    │ categories   │
    └──────────────┘
```

---

## Request-Response Cycle

```
CLIENT REQUEST
    │
    ├─ POST /api/upload
    │  ├─ File validation
    │  ├─ File save
    │  ├─ Resume parsing
    │  └─ DB insert → JSON response
    │
    ├─ GET /api/search?keywords=python
    │  ├─ Parse keywords
    │  ├─ DB query all resumes
    │  ├─ Calculate scores
    │  ├─ Sort results
    │  └─ Return JSON array
    │
    ├─ GET /api/resumes
    │  ├─ DB query all
    │  ├─ Format data
    │  └─ Return JSON array
    │
    ├─ GET /api/resume/:id
    │  ├─ DB query by ID
    │  ├─ Include full text
    │  └─ Return JSON object
    │
    ├─ DELETE /api/resume/:id
    │  ├─ Find file
    │  ├─ Delete file
    │  ├─ DB delete record
    │  └─ Return success
    │
    ├─ GET /api/download/json
    │  ├─ Query all resumes
    │  ├─ Convert to JSON
    │  └─ Return file download
    │
    ├─ GET /api/download/csv
    │  ├─ Query all resumes
    │  ├─ Convert to CSV
    │  └─ Return file download
    │
    └─ Error Handlers
       ├─ 404 Not Found
       ├─ 500 Server Error
       └─ 413 File Too Large

BROWSER RESPONSE
    │
    └─ Display in UI
```

---

## Database Relationships

```
┌──────────────────────────┐
│ skill_categories         │
├──────────────────────────┤
│ id (PK)                  │
│ category_name            │
│ keywords (JSON)          │
│                          │
│ Categories:              │
│ - Backend                │
│ - Frontend               │
│ - Mobile                 │
│ - Database               │
│ - DevOps                 │
│ - Data                   │
│ - Testing                │
│ - Other                  │
└──────────────────────────┘
         │
         │ Referenced in
         │ Matching Logic
         │
┌────────▼───────────────────────────────────────┐
│ resumes                                        │
├────────────────────────────────────────────────┤
│ id (PK)                                        │
│ filename                                       │
│ original_filename                              │
│ email (INDEXED)                                │
│ phone                                          │
│ location                                       │
│ full_text (FULLTEXT INDEXED)                   │
│ skills (JSON) ◄─ Matched against skill_cat.  │
│ experience (JSON)                              │
│ education (JSON)                               │
│ match_score (INDEXED, 0-100%)                 │
│ uploaded_at (INDEXED)                          │
│ file_path (uploaded resume location)           │
└────────┬───────────────────────────────────────┘
         │
         │ References
         │
┌────────▼─────────────────────────┐
│ search_queries                   │
├──────────────────────────────────┤
│ id (PK)                          │
│ query (searched keywords)        │
│ results_count                    │
│ searched_at (INDEXED timestamp)  │
└──────────────────────────────────┘

         References
             │
┌────────────▼──────────────────────┐
│ users                              │
├────────────────────────────────────┤
│ id (PK)                            │
│ username (UNIQUE)                  │
│ email (INDEXED, UNIQUE)            │
│ password_hash                      │
│ created_at (timestamp)             │
└────────────────────────────────────┘
```

---

## File Structure & Flow

```
SERVER FILE SYSTEM
│
├─ backend/
│  ├─ uploads/
│  │  ├─ 20251111_153022_resume1.pdf
│  │  ├─ 20251111_153045_resume2.docx
│  │  └─ ... (temporary storage)
│  │
│  ├─ app.py
│  ├─ routes.py
│  ├─ parsers.py
│  ├─ models.py
│  ├─ config.py
│  └─ requirements.txt
│
├─ frontend/
│  ├─ index.html
│  ├─ styles.css
│  └─ script.js
│
└─ database/
   └─ schema.sql

DATABASE STORAGE
│
└─ MySQL: resume_parser
   ├─ resumes (main table, 4 tables total)
   │  └─ File references
   │     ├─ backend/uploads/20251111_153022_resume1.pdf
   │     └─ ... stored full_text in DB
   │
   ├─ search_queries (audit trail)
   └─ skill_categories (predefined matching)
```

---

## Technology Stack Layers

```
┌────────────────────────────────────────────┐
│  PRESENTATION LAYER (Browser)              │
│  ├─ HTML5 (index.html)                    │
│  ├─ CSS3 (styles.css)                     │
│  └─ JavaScript ES6 (script.js)            │
└────────────────────────────────────────────┘
                    │ HTTP/HTTPS/JSON
                    │
┌────────────────────▼────────────────────────┐
│  APPLICATION LAYER (Flask Server)          │
│  ├─ routes.py (REST API)                  │
│  ├─ parsers.py (Business Logic)           │
│  └─ app.py (Framework)                    │
└────────────────────┬────────────────────────┘
                    │ SQL Queries
                    │
┌────────────────────▼────────────────────────┐
│  DATA ACCESS LAYER (SQLAlchemy ORM)        │
│  ├─ models.py (Object Mappings)           │
│  └─ config.py (Connection Settings)       │
└────────────────────┬────────────────────────┘
                    │ TCP/IP Connection
                    │
┌────────────────────▼────────────────────────┐
│  DATABASE LAYER (MySQL)                    │
│  ├─ resume_parser database                │
│  ├─ 4 tables                              │
│  ├─ Indexes & Constraints                 │
│  └─ Persistent Storage                    │
└────────────────────────────────────────────┘
```

---

This architecture ensures:
- ✅ Separation of concerns
- ✅ Scalability
- ✅ Maintainability
- ✅ Performance
- ✅ Security
- ✅ Flexibility

