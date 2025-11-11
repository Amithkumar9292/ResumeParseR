import re
import json
from typing import Dict, List, Tuple
import PyPDF2
from docx import Document

class ResumeParser:
    """Parse resume files and extract information"""
    
    # Common skill keywords by category
    SKILL_KEYWORDS = {
        'Backend': ['python', 'java', 'nodejs', 'flask', 'django', 'spring', 'php', 
                   'csharp', '.net', 'golang', 'rust', 'ruby', 'scala', 'kotlin'],
        'Frontend': ['javascript', 'react', 'vue', 'angular', 'html', 'css', 'typescript', 
                    'jquery', 'bootstrap', 'tailwind', 'webpack', 'babel'],
        'Mobile': ['ios', 'android', 'swift', 'kotlin', 'react native', 'flutter', 'xamarin'],
        'Database': ['mysql', 'postgresql', 'mongodb', 'oracle', 'sql server', 'dynamodb', 
                    'redis', 'elasticsearch', 'cassandra', 'firestore'],
        'DevOps': ['docker', 'kubernetes', 'aws', 'azure', 'gcp', 'terraform', 'jenkins', 
                  'ci/cd', 'git', 'gitlab', 'github', 'linux'],
        'Data': ['machine learning', 'tensorflow', 'pytorch', 'scikit-learn', 'data analysis', 
                'sql', 'r', 'spark', 'hadoop', 'pandas', 'numpy'],
        'Testing': ['junit', 'pytest', 'selenium', 'testng', 'cypress', 'jest', 'mocha', 'rspec'],
        'Other': ['rest', 'api', 'graphql', 'microservices', 'agile', 'scrum']
    }
    
    def __init__(self):
        self.resume_text = ""
        self.extracted_data = {
            'email': None,
            'phone': None,
            'location': None,
            'skills': [],
            'experience': [],
            'education': [],
            'full_text': ''
        }
    
    def parse_file(self, file_path: str) -> Dict:
        """Main method to parse resume file"""
        file_extension = file_path.lower().split('.')[-1]
        
        if file_extension == 'pdf':
            self.resume_text = self._extract_from_pdf(file_path)
        elif file_extension == 'docx':
            self.resume_text = self._extract_from_docx(file_path)
        elif file_extension == 'txt':
            self.resume_text = self._extract_from_txt(file_path)
        else:
            raise ValueError(f"Unsupported file format: {file_extension}")
        
        self.extracted_data['full_text'] = self.resume_text
        
        # Extract information
        self.extracted_data['email'] = self._extract_email()
        self.extracted_data['phone'] = self._extract_phone()
        self.extracted_data['location'] = self._extract_location()
        self.extracted_data['skills'] = self._extract_skills()
        self.extracted_data['experience'] = self._extract_experience()
        self.extracted_data['education'] = self._extract_education()
        
        return self.extracted_data
    
    def _extract_from_pdf(self, file_path: str) -> str:
        """Extract text from PDF file"""
        text = ""
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
        except Exception as e:
            print(f"Error reading PDF: {e}")
        return text
    
    def _extract_from_docx(self, file_path: str) -> str:
        """Extract text from DOCX file"""
        text = ""
        try:
            doc = Document(file_path)
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"
        except Exception as e:
            print(f"Error reading DOCX: {e}")
        return text
    
    def _extract_from_txt(self, file_path: str) -> str:
        """Extract text from TXT file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        except Exception as e:
            print(f"Error reading TXT: {e}")
            return ""
    
    def _extract_email(self) -> str:
        """Extract email address from resume text"""
        pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
        matches = re.findall(pattern, self.resume_text)
        return matches[0] if matches else None
    
    def _extract_phone(self) -> str:
        """Extract phone number from resume text"""
        patterns = [
            r'[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}',
            r'[0-9]{10}',
            r'[\+][0-9]{1,3}[0-9]{6,14}'
        ]
        for pattern in patterns:
            matches = re.findall(pattern, self.resume_text)
            if matches:
                return matches[0]
        return None
    
    def _extract_location(self) -> str:
        """Extract location information"""
        # Look for patterns like "City, State" or "City, Country"
        pattern = r'([A-Z][a-z]+),\s*([A-Z]{2}|[A-Z][a-z]+)'
        matches = re.findall(pattern, self.resume_text)
        if matches:
            city, state = matches[0]
            return f"{city}, {state}"
        return None
    
    def _extract_skills(self) -> List[str]:
        """Extract skills from resume"""
        text_lower = self.resume_text.lower()
        found_skills = []
        
        for category, keywords in self.SKILL_KEYWORDS.items():
            for keyword in keywords:
                if keyword.lower() in text_lower:
                    found_skills.append(keyword)
        
        # Remove duplicates and return
        return list(set(found_skills))
    
    def _extract_experience(self) -> List[Dict]:
        """Extract work experience"""
        experiences = []
        
        # Pattern to find job entries (simple approach)
        # Look for lines with common job titles
        job_titles = ['developer', 'engineer', 'manager', 'analyst', 'designer', 
                     'architect', 'lead', 'senior', 'junior', 'intern']
        
        lines = self.resume_text.split('\n')
        current_exp = None
        
        for i, line in enumerate(lines):
            line_lower = line.lower().strip()
            
            # Check if line contains job title
            if any(title in line_lower for title in job_titles) and len(line) > 5:
                if current_exp and current_exp.get('title'):
                    experiences.append(current_exp)
                
                current_exp = {
                    'title': line.strip(),
                    'company': '',
                    'description': ''
                }
                
                # Try to find company name in next lines
                if i + 1 < len(lines):
                    next_line = lines[i + 1].strip()
                    if next_line and not any(char.isdigit() for char in next_line[:3]):
                        current_exp['company'] = next_line
        
        if current_exp and current_exp.get('title'):
            experiences.append(current_exp)
        
        return experiences
    
    def _extract_education(self) -> List[Dict]:
        """Extract education information"""
        education = []
        
        degrees = ['bachelor', 'master', 'phd', 'diploma', 'associate', 'b.s.', 'm.s.', 
                  'b.a.', 'm.a.', 'b.tech', 'm.tech']
        
        lines = self.resume_text.split('\n')
        
        for line in lines:
            line_lower = line.lower()
            if any(degree in line_lower for degree in degrees):
                education.append({'degree': line.strip()})
        
        return education
    
    @staticmethod
    def calculate_match_score(resume_skills: List[str], required_keywords: List[str]) -> float:
        """Calculate match score between resume skills and required keywords"""
        if not required_keywords:
            return 0.0
        
        resume_skills_lower = [s.lower() for s in resume_skills]
        required_lower = [k.lower() for k in required_keywords]
        
        matches = sum(1 for req in required_lower if any(req in skill for skill in resume_skills_lower))
        score = matches / len(required_keywords)
        
        return round(score * 100, 2)
