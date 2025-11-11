"""
Sample resumes for testing the Resume Parser application.
These are in-memory test data that can be saved as actual files for testing.
"""

SAMPLE_RESUME_1 = """
GIULIA DONATO
Detroit, MI
Email: giulia@email.com
Phone: (313) 555-0100

PROFESSIONAL SUMMARY
Experienced Python Developer with 5+ years in backend development and API design.
Strong expertise in Django, Restful APIs, and database optimization.

EXPERIENCE
Python Developer Intern
Knowton - Chicago, IL
April 2016 - April 2017
• Worked alongside another developer to implement RESTful APIs in Django
• Enabled internal analytics team to increase reporting speed
• Implemented automated testing for backend services

Senior Backend Developer
TechCorp Solutions - Detroit, MI
May 2017 - Present
• Led development of microservices architecture using Python and Flask
• Optimized database queries reducing load time by 40%
• Managed team of 3 junior developers

TECHNICAL SKILLS
Languages: Python, Java, JavaScript, SQL, R
Frameworks: Django, Flask, Restful, Spring, Node.js
Databases: MySQL, PostgreSQL, MongoDB, Elasticsearch
DevOps: Docker, Kubernetes, AWS, Jenkins, CI/CD
Tools: Git, GitHub, GitLab, Jira, Linux

EDUCATION
Bachelor of Science in Computer Science
University of Michigan - Ann Arbor, MI
Graduated: May 2015
"""

SAMPLE_RESUME_2 = """
ALEX KUMAR
New York, NY
Email: alex.kumar@email.com
Phone: (212) 555-0102

SUMMARY
Full Stack Developer with 6+ years experience building scalable web applications.
Specialized in React, Node.js, and cloud deployment on AWS.

WORK EXPERIENCE
Senior Full Stack Engineer
StartupXYZ - New York, NY
July 2019 - Present
• Architected and built microservices using Node.js and Express
• Developed responsive React UIs for 2M+ users
• Reduced API response time by 60% through optimization
• Led migration to serverless architecture on AWS

Full Stack Developer
WebAgency Inc - Boston, MA
January 2018 - June 2019
• Built real-time collaboration features using WebSockets
• Implemented automated testing with Jest and Cypress
• Deployed applications to AWS and Azure

CORE COMPETENCIES
Frontend: React, Vue.js, Angular, HTML5, CSS3, TypeScript, Bootstrap, Tailwind
Backend: Node.js, Express, Python, Django, GraphQL
Databases: PostgreSQL, MongoDB, Redis, DynamoDB
Cloud: AWS, Azure, Google Cloud, Docker, Kubernetes
Testing: Jest, Mocha, Cypress, Selenium, Pytest

EDUCATION
BS in Information Technology
Northeastern University - Boston, MA
May 2017
"""

SAMPLE_RESUME_3 = """
EMMA WILSON
San Francisco, CA
Email: emma.wilson@email.com
Phone: (415) 555-0103

PROFESSIONAL PROFILE
UI/UX Designer with 7+ years of experience creating intuitive user interfaces.
Expert in design systems, user research, and accessibility standards.

EXPERIENCE
Lead UX Designer
DesignHouse Creative - San Francisco, CA
March 2020 - Present
• Led design system creation serving 50+ product teams
• Conducted user research with 500+ participants improving adoption by 35%
• Mentored team of 4 junior designers
• Implemented accessibility standards (WCAG 2.1 AA compliance)

UX Designer
Digital Solutions Co - San Francisco, CA
June 2018 - February 2020
• Designed user flows and wireframes for mobile and web applications
• Collaborated with developers and product managers on feature releases
• Created interactive prototypes using Figma and Adobe XD
• A/B tested designs resulting in 25% improvement in conversion

SKILLS
Design Tools: Figma, Adobe XD, Sketch, Photoshop, Illustrator
Frontend: HTML, CSS, JavaScript, React
Research: User Testing, Interviews, Analytics, Heatmaps
Other: Design Systems, Accessibility (WCAG), Prototyping, Wireframing, User Research

EDUCATION
Master of Design (Interaction Design)
Carnegie Mellon University - Pittsburgh, PA
May 2017

Bachelor of Fine Arts (Graphic Design)
California College of the Arts - Oakland, CA
May 2015
"""

SAMPLE_RESUME_4 = """
JAMES ANDERSON
Seattle, WA
Email: james.anderson@email.com
Phone: (206) 555-0104

HEADLINE
Cloud Architect & DevOps Engineer with 8+ years scaling enterprise systems.

PROFESSIONAL EXPERIENCE
Cloud Infrastructure Architect
CloudTech Systems - Seattle, WA
August 2020 - Present
• Designed and deployed containerized microservices on Kubernetes
• Established CI/CD pipelines using Jenkins and GitLab
• Reduced infrastructure costs by 45% through optimization
• Led migration of legacy systems to AWS (EC2, S3, RDS, Lambda)
• Implemented disaster recovery and backup strategies

DevOps Engineer
InfoSystem Corp - Seattle, WA
February 2018 - July 2020
• Managed infrastructure for 100+ microservices
• Implemented Docker containerization for all applications
• Automated deployment using Terraform and Ansible
• Reduced deployment time from 4 hours to 15 minutes

TECHNICAL EXPERTISE
Cloud Platforms: AWS (EC2, ECS, Lambda, S3, RDS), Azure, Google Cloud
Containerization: Docker, Kubernetes, Docker Compose
IaC & Config: Terraform, CloudFormation, Ansible, Puppet
CI/CD: Jenkins, GitLab CI, GitHub Actions, Travis CI
Monitoring: Prometheus, Grafana, ELK Stack, DataDog
Operating Systems: Linux, Ubuntu, CentOS, Windows Server

EDUCATION
BS Computer Science
University of Washington - Seattle, WA
May 2015
"""

SAMPLE_RESUME_5 = """
SOPHIA MARTINEZ
Austin, TX
Email: sophia.martinez@email.com
Phone: (512) 555-0105

OBJECTIVE
Data Scientist with 6+ years in machine learning and predictive analytics.
Expertise in Python, TensorFlow, and big data technologies.

PROFESSIONAL BACKGROUND
Senior Data Scientist
DataInnovate AI - Austin, TX
April 2021 - Present
• Built recommendation engine using collaborative filtering, serving 10M+ users
• Developed NLP models for sentiment analysis and text classification
• Led team of 3 data scientists on machine learning projects
• Improved model accuracy by 22% through feature engineering

Data Scientist
Analytics Pro Inc - Austin, TX
June 2019 - March 2021
• Created predictive models for customer churn (92% accuracy)
• Implemented ETL pipelines processing 50GB+ daily data
• Built dashboards in Tableau for business intelligence
• Deployed ML models using Flask and Docker

TECHNICAL SKILLS
Languages: Python, R, SQL, Java, Scala
ML/AI: TensorFlow, PyTorch, scikit-learn, XGBoost, Keras
Data Tools: Pandas, NumPy, Spark, Hadoop, Hive
Databases: MySQL, PostgreSQL, MongoDB, Cassandra
Visualization: Tableau, Matplotlib, Seaborn, Plotly

EDUCATION
MS Data Science
University of Texas at Austin - Austin, TX
May 2018

BS Mathematics
University of Texas at Austin - Austin, TX
May 2016
"""

SAMPLE_RESUME_6 = """
DAVID CHEN
Boston, MA
Email: david.chen@email.com
Phone: (617) 555-0106

PROFILE
Senior Java Developer with 9+ years in enterprise application development.
Specialized in Spring Boot, microservices, and system design.

CAREER HISTORY
Principal Engineer
EnterpriseApp Systems - Boston, MA
September 2021 - Present
• Architected microservices platform using Spring Cloud
• Led development of 15-person team on core banking system
• Reduced system latency by 50% through optimization
• Managed database migration from Oracle to PostgreSQL

Senior Backend Engineer
FinTech Solutions - Boston, MA
January 2019 - August 2021
• Developed REST APIs serving 5M+ transactions daily
• Implemented authentication using OAuth 2.0 and JWT
• Optimized SQL queries reducing query time by 40%
• Mentored junior developers on best practices

TECHNICAL COMPETENCIES
Languages: Java, Python, JavaScript, SQL, Kotlin
Frameworks: Spring Boot, Spring Cloud, Hibernate, JUnit
Databases: Oracle, MySQL, PostgreSQL, MongoDB
Cloud: AWS, Docker, Kubernetes, Jenkins
Messaging: Apache Kafka, RabbitMQ, JMS

EDUCATION
BS Computer Engineering
Massachusetts Institute of Technology - Cambridge, MA
May 2014
"""

SAMPLE_RESUME_7 = """
LISA JOHNSON
Denver, CO
Email: lisa.johnson@email.com
Phone: (303) 555-0107

SUMMARY
Product Manager with 8+ years launching successful SaaS products.
Track record of growing user base from 0 to 500K+ users.

EXPERIENCE
Senior Product Manager
SaaS Innovations Inc - Denver, CO
June 2020 - Present
• Led product strategy resulting in 40% YoY revenue growth
• Managed cross-functional team of 12 (engineers, designers, marketers)
• Launched 5 major features through agile development cycles
• Increased user retention from 65% to 82% through optimization

Product Manager
StartupHub - Denver, CO
January 2018 - May 2020
• Defined product roadmap and prioritized features
• Conducted user research with 200+ customers
• Increased daily active users by 120% through UX improvements
• Managed $2M annual product budget

SKILLS
Product Management: Roadmapping, Prioritization, Agile/Scrum
Analytics: Google Analytics, Mixpanel, Amplitude, SQL
Tools: Jira, Confluence, Figma, Miro, Excel
Business: P&L Management, Stakeholder Management, Strategy
Technical Literacy: REST APIs, Databases, Cloud Architecture

EDUCATION
MBA Product Management
University of Colorado Boulder - Boulder, CO
May 2017

BS Business Administration
University of Colorado Boulder - Boulder, CO
May 2015
"""
