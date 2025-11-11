# Resume Parser - Quick Start Guide

## 🚀 Get Started in 5 Minutes

### Prerequisites
- Python 3.8+ installed
- MySQL Server installed and running
- Port 5000 available

### Quick Setup

#### 1️⃣ Create Database (Windows PowerShell)

```powershell
# Connect to MySQL
mysql -u root -p

# In MySQL console:
CREATE DATABASE resume_parser;
USE resume_parser;
SOURCE database/schema.sql;
EXIT;
```

#### 2️⃣ Install Python Dependencies

```powershell
cd backend
pip install -r requirements.txt
```

#### 3️⃣ Update Database Configuration

Edit `backend/config.py` line 19:
```python
SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/resume_parser'
```

Replace `YOUR_PASSWORD` with your MySQL password.

#### 4️⃣ Run Backend Server

```powershell
cd backend
python app.py
```

You should see:
```
* Running on http://0.0.0.0:5000
```

#### 5️⃣ Open Application

Open your browser and go to:
```
http://localhost:5000
```

## 🎯 First Steps

1. **Upload a Resume**
   - Click "Upload Resumes" tab
   - Drag & drop a PDF, DOCX, or TXT file
   - Click "Upload Resumes"

2. **Search & Filter**
   - Click "Filter & Rank" tab
   - Type keywords: "Python, Django, Rest API"
   - Click "Search"
   - See ranked results by match score

3. **View Details**
   - Click "View Full Details" on any result
   - See extracted: Email, Phone, Skills, Experience, Education

4. **Export Results**
   - Click "Download JSON" or "Download CSV"
   - Save results to your computer

## 🔧 Troubleshooting

**MySQL Connection Error?**
```powershell
# Check MySQL is running
mysql -u root -p

# If error, update password in backend/config.py line 19
```

**Module Not Found?**
```powershell
pip install -r requirements.txt
```

**Port 5000 In Use?**
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill process (replace PID)
taskkill /PID YOUR_PID /F

# Or change port in backend/app.py last line:
app.run(debug=True, host='0.0.0.0', port=5001)
```

## 📁 File Locations

- **HTML/CSS/JS**: `frontend/` folder
- **Python Backend**: `backend/` folder
- **Database Schema**: `database/schema.sql`
- **Config**: `backend/config.py`

## 🌐 Access Points

- **Frontend**: http://localhost:5000
- **API Base**: http://localhost:5000/api
- **MySQL**: localhost:3306

## ✅ Features Ready to Use

✅ Upload resumes (PDF, DOCX, TXT)
✅ Parse and extract data automatically
✅ Search by keywords
✅ Rank candidates by match score
✅ View full resume details
✅ Export to JSON/CSV
✅ Delete resumes
✅ Clear all data

## 📚 Full Documentation

See `README.md` for detailed setup and API documentation.
See `ARCHITECTURE.md` for system design details.

## 🎓 Example Keywords

Try searching with these:
- "Python Developer"
- "Java, Spring, MySQL"
- "React, JavaScript, HTML"
- "DevOps, Docker, Kubernetes"
- "Data Science, Machine Learning"

Happy recruiting! 🎯
