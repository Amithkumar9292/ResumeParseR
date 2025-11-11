# Resume Parser - Step-by-Step Setup Guide (Windows PowerShell)

## Complete Installation Instructions

This guide provides detailed step-by-step instructions to get your Resume Parser running on Windows.

---

## ✅ Pre-Installation Checklist

Before you start, ensure you have:
- [ ] Python 3.8 or higher installed
- [ ] MySQL Server 5.7 or higher installed
- [ ] MySQL is running as a service
- [ ] Git Bash or PowerShell available
- [ ] ~500MB free disk space

---

## 📋 Step 1: Verify Prerequisites

### Check Python Installation
```powershell
python --version
# Should show: Python 3.8.x or higher
```

### Check MySQL Installation
```powershell
mysql --version
# Should show: mysql Ver x.x.x for Windows
```

If either is missing, download and install:
- Python: https://www.python.org/downloads/
- MySQL: https://dev.mysql.com/downloads/mysql/

---

## 🗄️ Step 2: Create and Setup Database

### 2.1 Connect to MySQL
```powershell
mysql -u root -p
```
- When prompted, enter your MySQL root password
- You should see: `mysql>`

### 2.2 Create Database
```sql
CREATE DATABASE IF NOT EXISTS resume_parser;
```

### 2.3 Use the Database
```sql
USE resume_parser;
```

### 2.4 Import Schema
```sql
SOURCE database/schema.sql;
```

Or if that doesn't work:
```sql
-- You can manually paste contents of database/schema.sql here
```

### 2.5 Verify Tables Created
```sql
SHOW TABLES;
```

You should see:
```
+---------------------------+
| Tables_in_resume_parser   |
+---------------------------+
| resumes                   |
| search_queries            |
| skill_categories          |
| users                     |
+---------------------------+
```

### 2.6 Exit MySQL
```sql
EXIT;
```

---

## 🐍 Step 3: Setup Python Environment

### 3.1 Navigate to Project
```powershell
cd e:\RES_PAR
```

### 3.2 Create Virtual Environment (Optional but Recommended)
```powershell
python -m venv venv
```

### 3.3 Activate Virtual Environment
```powershell
# On PowerShell:
.\venv\Scripts\Activate.ps1

# You should see (venv) at the start of your prompt
```

**Note**: If you get an execution policy error:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 3.4 Navigate to Backend
```powershell
cd backend
```

### 3.5 Install Python Packages
```powershell
pip install -r requirements.txt
```

This will install:
- Flask 2.3.0
- Flask-CORS 4.0.0
- SQLAlchemy 2.0.19
- PyPDF2 3.0.1
- python-docx 0.8.11
- MySQL connector
- And dependencies

Wait for installation to complete (3-5 minutes).

### 3.6 Verify Installation
```powershell
pip list
```

You should see all packages listed.

---

## ⚙️ Step 4: Configure Database Connection

### 4.1 Edit Configuration File
Open `backend/config.py` in your text editor:
```powershell
notepad config.py
```

### 4.2 Find Line 19
```python
SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
    'mysql+pymysql://root:password@localhost:3306/resume_parser'
```

### 4.3 Update Credentials
Replace `password` with your MySQL root password:
```python
SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:YOUR_MYSQL_PASSWORD@localhost:3306/resume_parser'
```

Example:
```python
SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:MyPassword123@localhost:3306/resume_parser'
```

### 4.4 Save File
Press `Ctrl + S` and close notepad.

---

## 🚀 Step 5: Start the Backend Server

### 5.1 Ensure You're in Backend Folder
```powershell
# You should be in: e:\RES_PAR\backend
# With (venv) at the start of prompt if using virtual environment
```

### 5.2 Run Flask Application
```powershell
python app.py
```

### 5.3 Verify Server Started
You should see:
```
WARNING: This is a development server. Do not use it in production.
 * Running on http://0.0.0.0:5000
```

Keep this window open. The server is now running!

---

## 🌐 Step 6: Access the Application

### 6.1 Open Web Browser
Open your favorite web browser (Chrome, Firefox, Edge, etc.)

### 6.2 Navigate to Application
```
http://localhost:5000
```

### 6.3 You Should See
- Header: "Resume Parser - Smart resume filtering for recruiters"
- Two tabs: "Upload Resumes" and "Filter & Rank"
- Upload interface with drag & drop zone
- Total Resumes: 0

**Congratulations! Your application is running!** 🎉

---

## 📤 Step 7: Test Upload Feature

### 7.1 Create a Test Resume File
Create a simple text file named `test_resume.txt` with:
```
JOHN SMITH
New York, NY
Email: john@email.com
Phone: (212) 555-0100

EXPERIENCE
Python Developer at TechCorp - 2020-Present
• Developed Flask applications
• SQL and REST API development

SKILLS
Python, Django, Flask, MySQL, PostgreSQL, Docker, JavaScript
```

### 7.2 Upload Test Resume
1. Click "Upload Resumes" tab
2. Click "Browse Files" or drag file into drop zone
3. Select your `test_resume.txt`
4. Click "Upload Resumes"
5. See success message

### 7.3 Verify Upload
- Check "Total Resumes" count increased to 1
- Your resume should appear in "Uploaded Resumes" section

---

## 🔍 Step 8: Test Search Feature

### 8.1 Go to Filter Tab
Click "Filter & Rank" tab

### 8.2 Enter Keywords
In search box, type:
```
Python Developer
```

### 8.3 Click Search
Results should show your uploaded resume with:
- Match Score: 100%
- Extracted Skills: Python, Django, Flask, MySQL, etc.
- Extracted Email and Phone

### 8.4 Try More Searches
- Search for: `Docker, Kubernetes` (partial match)
- Search for: `Java` (no match, score 0%)

---

## 💾 Step 9: Test Export Features

### 9.1 Download JSON
Click "Download JSON" button
- A file `resumes_YYYYMMDD_HHMMSS.json` will download
- Open it to see all resume data in JSON format

### 9.2 Download CSV
Click "Download CSV" button
- A file `resumes_YYYYMMDD_HHMMSS.csv` will download
- Open in Excel to see tabular data

---

## 🎯 Step 10: Basic Operations

### View Resume Details
1. Click "View Full Details" on any result
2. Modal popup shows all extracted information
3. Click ✕ to close modal

### Delete a Resume
1. Click "Delete" button on any resume
2. Confirm deletion
3. Resume removed from database

### Clear All
1. Click "Clear All" link in header (top right)
2. Confirm deletion
3. All resumes deleted at once

---

## 🛠️ Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'flask'"
**Solution**: 
```powershell
pip install -r requirements.txt
```

### Issue: "Can't connect to MySQL server"
**Checklist**:
- [ ] MySQL server is running (check Windows Services)
- [ ] Correct password in config.py
- [ ] Database URL is correct
- [ ] MySQL port is 3306 (default)

**Test Connection**:
```powershell
mysql -u root -p -h localhost
```

### Issue: "Port 5000 is already in use"
**Solution 1 - Stop other processes**:
```powershell
netstat -ano | findstr :5000
# Note the PID
taskkill /PID YOUR_PID /F
```

**Solution 2 - Use different port**:
Edit `backend/app.py` last line:
```python
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Issue: "Execution Policy" error
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Issue: Database tables not created
**Check database**:
```powershell
mysql -u root -p
USE resume_parser;
SHOW TABLES;
```

**Recreate schema**:
```sql
DROP DATABASE resume_parser;
CREATE DATABASE resume_parser;
USE resume_parser;
SOURCE ../database/schema.sql;
```

---

## 📁 Directory Structure After Setup

```
e:\RES_PAR\
├── frontend/
│   ├── index.html          ✅ Loaded by Flask
│   ├── styles.css          ✅ Styles
│   └── script.js           ✅ Frontend logic
├── backend/
│   ├── app.py              ✅ Running
│   ├── config.py           ✅ Updated with password
│   ├── models.py           ✅ Database models
│   ├── routes.py           ✅ API routes
│   ├── parsers.py          ✅ Parser logic
│   ├── requirements.txt    ✅ Installed
│   ├── uploads/            ✅ Resume files
│   └── venv/               ✅ Virtual environment (optional)
├── database/
│   └── schema.sql          ✅ Database created
├── README.md               ✅ Documentation
└── PROJECT_SUMMARY.md      ✅ Summary
```

---

## 🔄 Regular Operations

### Start Application (after initial setup)

**Terminal 1 - Backend**:
```powershell
cd e:\RES_PAR\backend
.\venv\Scripts\Activate.ps1    # If using venv
python app.py
```

**Terminal 2 - Frontend**:
```powershell
# Open browser to http://localhost:5000
```

### Stop Application
Press `Ctrl + C` in the Flask terminal

### Reset Database
```powershell
mysql -u root -p < database/schema.sql
```

---

## 🚀 Next Steps

1. **Upload Test Resumes**
   - Convert sample_resumes.py data to PDF/DOCX files
   - Test with multiple resumes

2. **Fine-tune Search**
   - Adjust skill keywords in parsers.py
   - Test matching algorithms

3. **Customize Design**
   - Modify colors in styles.css
   - Update branding in index.html

4. **Prepare for Production**
   - Set DEBUG = False in config.py
   - Configure HTTPS
   - Set proper SECRET_KEY
   - Use production database

---

## 📚 Documentation Reference

| File | Purpose |
|------|---------|
| README.md | Complete guide |
| QUICKSTART.md | 5-minute setup |
| ARCHITECTURE.md | System design |
| PROJECT_SUMMARY.md | Project overview |
| config.py | Configuration |
| schema.sql | Database setup |

---

## ✅ Installation Checklist

- [ ] Python installed and verified
- [ ] MySQL installed and running
- [ ] Database created with schema
- [ ] Python packages installed
- [ ] config.py updated with password
- [ ] Backend server started successfully
- [ ] Application accessible at localhost:5000
- [ ] Test upload completed
- [ ] Test search completed
- [ ] Export features working

---

## 🎓 You're All Set!

Your Resume Parser is ready to use. 

**Key Information**:
- **Frontend URL**: http://localhost:5000
- **API Base**: http://localhost:5000/api
- **Database**: resume_parser
- **Backend Port**: 5000

---

**Need Help?** Check the README.md and ARCHITECTURE.md files.

Happy recruiting! 🎯
