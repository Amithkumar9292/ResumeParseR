# Resume Parser - Setup and Installation Guide

## Project Overview

Resume Parser is a smart resume filtering system for recruiters that allows:
- Upload resumes in PDF, DOCX, and TXT formats
- Automatic parsing and extraction of candidate information
- Intelligent keyword-based filtering and ranking
- Export results in JSON and CSV formats

## Technology Stack

- **Frontend**: HTML5, CSS3, JavaScript (ES6)
- **Backend**: Python Flask
- **Database**: MySQL
- **Parsing**: PyPDF2, python-docx

## Prerequisites

Before you begin, ensure you have the following installed:

1. **Python 3.8+** - [Download](https://www.python.org/downloads/)
2. **MySQL Server 5.7+** - [Download](https://dev.mysql.com/downloads/mysql/)
3. **Git** (optional) - [Download](https://git-scm.com/)

## Installation Steps

### Step 1: Install Python Dependencies

Navigate to the backend folder and install required packages:

```bash
cd backend
pip install -r requirements.txt
```

### Step 2: Setup MySQL Database

1. Open MySQL Command Line or MySQL Workbench
2. Execute the SQL script to create the database and tables:

```bash
mysql -u root -p < ../database/schema.sql
```

3. Enter your MySQL root password when prompted

**Or manually:**
1. Open MySQL Workbench or command line
2. Create the database:
```sql
CREATE DATABASE IF NOT EXISTS resume_parser;
USE resume_parser;
```
3. Import the schema:
```sql
SOURCE database/schema.sql;
```

### Step 3: Configure Database Connection

Edit `backend/config.py` and update the database URI:

```python
SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:your_password@localhost:3306/resume_parser'
```

Replace:
- `root` with your MySQL username
- `your_password` with your MySQL password
- `localhost` with your MySQL host if different

### Step 4: Create Uploads Directory

The backend automatically creates the uploads folder, but you can manually create it:

```bash
mkdir backend/uploads
```

### Step 5: Run the Flask Application

Start the backend server:

```bash
cd backend
python app.py
```

You should see:
```
* Running on http://0.0.0.0:5000
```

### Step 6: Open the Frontend

1. Open a web browser
2. Navigate to: `http://localhost:5000`

Alternatively, you can open `frontend/index.html` directly, but API calls will only work if the backend is running.

## Usage Guide

### Upload Resumes

1. Click the "Upload Resumes" tab
2. Drag and drop resume files or click "Browse Files"
3. Supported formats: PDF, DOCX, TXT (Max 5MB per file)
4. Click "Upload Resumes" button

### Search and Filter

1. Click the "Filter & Rank" tab
2. Enter keywords (e.g., "Python Developer", "SQL, Docker")
3. Click "Search" button
4. Results are automatically ranked by match score (0-100%)
5. Click "View Full Details" to see complete resume information

### Download Results

- **JSON**: Download all resumes in JSON format
- **CSV**: Download all resumes in CSV format with basic information

### Manage Resumes

- Click "View" to see full resume details
- Click "Delete" to remove a resume
- Click "Clear All" to delete all resumes at once

## API Endpoints

### Upload Resume
```
POST /api/upload
Content-Type: multipart/form-data
Body: file (resume file)
```

### Search Resumes
```
GET /api/search?keywords=java,python,developer
```

### Get All Resumes
```
GET /api/resumes
```

### Get Resume Details
```
GET /api/resume/<resume_id>
```

### Delete Resume
```
DELETE /api/resume/<resume_id>
```

### Download as JSON
```
GET /api/download/json
```

### Download as CSV
```
GET /api/download/csv
```

### Clear All Resumes
```
DELETE /api/clear-all
```

### Get Statistics
```
GET /api/stats
```

## Project Structure

```
RES_PAR/
├── frontend/
│   ├── index.html          # Main HTML page
│   ├── styles.css          # Responsive styling
│   └── script.js           # JavaScript logic
├── backend/
│   ├── app.py              # Flask application entry point
│   ├── config.py           # Configuration settings
│   ├── models.py           # SQLAlchemy database models
│   ├── routes.py           # API endpoints
│   ├── parsers.py          # Resume parsing logic
│   ├── requirements.txt    # Python dependencies
│   └── uploads/            # Temporary resume file storage
├── database/
│   └── schema.sql          # MySQL database schema
├── ARCHITECTURE.md         # Detailed architecture documentation
└── README.md              # This file
```

## Configuration

### Environment Variables (Optional)

Create a `.env` file in the backend folder:

```
FLASK_ENV=development
FLASK_DEBUG=1
DATABASE_URL=mysql+pymysql://root:password@localhost:3306/resume_parser
SECRET_KEY=your-secret-key-here
```

Then update `backend/app.py` to load from `.env`:

```python
from dotenv import load_dotenv
load_dotenv()
```

### Production Deployment

For production, update `config.py`:

1. Set `DEBUG = False`
2. Set appropriate `SECRET_KEY`
3. Configure proper database connection
4. Update `CORS_ORIGINS` to your domain

## Database Schema

### resumes Table
- **id**: Primary key
- **filename**: Stored filename with timestamp
- **original_filename**: Original uploaded filename
- **email**: Extracted email address
- **phone**: Extracted phone number
- **location**: Extracted location
- **full_text**: Complete resume text
- **skills**: JSON array of extracted skills
- **experience**: JSON array of job experiences
- **education**: JSON array of education entries
- **match_score**: Match percentage (0-100)
- **uploaded_at**: Upload timestamp
- **file_path**: Path to stored file

## Troubleshooting

### "Connection refused" Error
- Ensure MySQL server is running
- Check database credentials in `config.py`
- Verify MySQL is listening on `localhost:3306`

### "File too large" Error
- Maximum file size is 5MB
- Compress your resume or remove images

### "Module not found" Error
```bash
pip install -r requirements.txt
```

### Database Connection Error
```bash
# Test MySQL connection
mysql -u root -p -h localhost
```

### Port 5000 Already in Use
```bash
# Windows: Find and kill process using port 5000
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Linux/Mac:
lsof -i :5000
kill -9 <PID>
```

## Features

✅ Drag-and-drop resume upload
✅ PDF, DOCX, TXT file support
✅ Automatic resume parsing
✅ Skill extraction and recognition
✅ Keyword-based filtering
✅ Match score calculation
✅ Results ranking and sorting
✅ Export to JSON and CSV
✅ Responsive design
✅ Mobile-friendly interface
✅ Fast search and retrieval
✅ Database persistence

## Future Enhancements

- Advanced keyword matching with NLP
- Multi-language support
- User authentication and profiles
- Resume templates
- Bulk import from LinkedIn
- Email integration
- Duplicate resume detection
- Resume ATS scoring
- Interview scheduling
- Candidate pipeline management

## Performance Tips

1. **Index Important Fields**: Database queries are optimized with indexes on:
   - email
   - skills
   - match_score
   - uploaded_at

2. **File Storage**: Large files are stored in the `uploads/` directory with cleanup

3. **Database Optimization**:
   - FULLTEXT index on `full_text` for fast searching
   - JSON column support for skills, experience, education

## Security Notes

- File uploads are validated (whitelist: pdf, docx, txt)
- File size limited to 5MB
- SQL injection prevented with SQLAlchemy ORM
- CORS configured for API security
- Uploaded files stored in isolated directory

## Support and Documentation

For more information:
- Check `ARCHITECTURE.md` for system design
- Review `config.py` for configuration options
- See API documentation in routes.py

## License

This project is provided as-is for educational purposes.

## Author

Resume Parser Application

---

**Happy recruiting!** 🎯
