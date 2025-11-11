# Resume Parser Application - Architecture

## Project Structure

```
RES_PAR/
├── frontend/
│   ├── index.html          # Main HTML page
│   ├── styles.css          # Styling
│   └── script.js           # JavaScript frontend logic
├── backend/
│   ├── app.py              # Flask main application
│   ├── config.py           # Configuration settings
│   ├── models.py           # Database models
│   ├── routes.py           # API endpoints
│   ├── parsers.py          # Resume parsing logic
│   ├── requirements.txt    # Python dependencies
│   └── uploads/            # Uploaded resume files (temporary)
├── database/
│   └── schema.sql          # MySQL database schema
├── ARCHITECTURE.md         # This file
└── README.md              # Setup instructions
```

## Technology Stack

### Frontend
- **HTML5**: Markup structure
- **CSS3**: Responsive styling with modern design
- **JavaScript (ES6)**: Dynamic interactions, file upload, API communication

### Backend
- **Flask**: Lightweight Python web framework
- **Python-docx**: Extract text from DOCX files
- **PyPDF2**: Extract text from PDF files
- **python-dotenv**: Environment variable management

### Database
- **MySQL**: Relational database for storing resumes and extracted data
- **SQLAlchemy**: ORM for database operations

## Architecture Flow

```
┌─────────────────┐
│    Frontend     │
│  (HTML/CSS/JS)  │
└────────┬────────┘
         │ HTTP/JSON
         ▼
┌─────────────────┐
│   Flask API     │
│   (Backend)     │
└────────┬────────┘
         │ SQL Queries
         ▼
┌─────────────────┐
│   MySQL DB      │
│   (Resumes)     │
└─────────────────┘
```

## Database Schema

### resumes Table
- id (PK)
- filename
- email
- location
- skills (JSON)
- experience
- education
- match_score
- uploaded_at
- file_path

### users Table (optional for future)
- id (PK)
- username
- email

## API Endpoints

### Upload Resume
- **POST** `/api/upload`
- Request: multipart/form-data (resume file)
- Response: JSON with extracted resume data

### Search & Filter
- **GET** `/api/search`
- Query params: keywords (comma-separated)
- Response: Ranked list of matching resumes

### Download Results
- **GET** `/api/download/<format>`
- Params: format (json or csv)
- Response: File download

### Get Resume Details
- **GET** `/api/resume/<id>`
- Response: Full resume details

### Delete Resume
- **DELETE** `/api/resume/<id>`
- Response: Success confirmation

## Key Features

1. **Resume Upload**
   - Supports PDF, DOCX, TXT formats
   - Drag & drop interface
   - Multiple file upload

2. **Resume Parsing**
   - Extracts text from files
   - Identifies skills, experience, education
   - Extracts contact information

3. **Search & Filter**
   - Keyword-based search
   - Automatic ranking by match score
   - Returns top matching candidates

4. **Data Export**
   - JSON format download
   - CSV format download

5. **Database Management**
   - Store parsed resume data
   - Fast retrieval and search
   - Data persistence

## Security Considerations

- File type validation (whitelist: pdf, docx, txt)
- File size limit (max 5MB)
- Sanitize file uploads
- SQL injection prevention (SQLAlchemy ORM)
- CORS configuration for API

## Performance Features

- Asynchronous file processing
- Indexed database queries
- Caching for repeated searches
- Pagination for large result sets

## Setup Instructions

See README.md for detailed setup and installation steps.
