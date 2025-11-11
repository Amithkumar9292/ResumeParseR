-- Resume Parser Database Schema

CREATE DATABASE IF NOT EXISTS resume_parser;
USE resume_parser;

-- Table to store parsed resumes
CREATE TABLE IF NOT EXISTS resumes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    filename VARCHAR(255) NOT NULL,
    original_filename VARCHAR(255) NOT NULL,
    email VARCHAR(255),
    phone VARCHAR(20),
    location VARCHAR(255),
    full_text LONGTEXT,
    skills JSON,
    experience JSON,
    education JSON,
    match_score FLOAT DEFAULT 0,
    uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    file_path VARCHAR(500),
    INDEX idx_email (email),
    INDEX idx_skills (skills(100)),
    INDEX idx_match_score (match_score),
    INDEX idx_uploaded_at (uploaded_at),
    FULLTEXT INDEX ft_full_text (full_text)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Table to store search queries (optional for analytics)
CREATE TABLE IF NOT EXISTS search_queries (
    id INT AUTO_INCREMENT PRIMARY KEY,
    query TEXT NOT NULL,
    results_count INT,
    searched_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_searched_at (searched_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Table to store users (for future multi-user support)
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(255) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_email (email)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Table to store skill categories for better matching
CREATE TABLE IF NOT EXISTS skill_categories (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL UNIQUE,
    keywords JSON
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert common skill categories
INSERT INTO skill_categories (category_name, keywords) VALUES
('Backend Development', '["python", "java", "nodejs", "flask", "django", "spring", "php", "csharp", ".net", "golang", "rust", "ruby"]'),
('Frontend Development', '["javascript", "react", "vue", "angular", "html", "css", "typescript", "jquery", "bootstrap", "tailwind"]'),
('Mobile Development', '["ios", "android", "swift", "kotlin", "react native", "flutter", "xamarin"]'),
('Database', '["mysql", "postgresql", "mongodb", "oracle", "sql server", "dynamodb", "redis", "elasticsearch"]'),
('DevOps & Cloud', '["docker", "kubernetes", "aws", "azure", "gcp", "terraform", "jenkins", "ci/cd", "git", "gitlab"]'),
('Data & AI', '["python", "machine learning", "tensorflow", "pytorch", "scikit-learn", "data analysis", "sql", "r", "spark", "hadoop"]'),
('Testing', '["junit", "pytest", "selenium", "testng", "cypress", "jest", "mocha", "rspec"]'),
('Other', '["agile", "scrum", "rest", "graphql", "microservices", "linux", "windows", "macos"]);
