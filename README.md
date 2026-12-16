# AI Career & Resume Intelligence Platform

An intelligent resume analysis and candidate screening platform that evaluates resume-job alignment, identifies skill gaps, calculates profile scores, ranks candidates, and generates actionable career recommendations.

<p align="center">
  <b>Analyze • Match • Evaluate • Improve</b>
</p>

## 🚀 Live Demo

[Launch AI Career & Resume Intelligence Platform](https://ai-career-resume-intelligence-pecwvv54eyylhxvpdapptnp.streamlit.app/)

## 📌 GitHub Repository

[View Source Code](https://github.com/Subasakthi123/AI-Career-Resume-Intelligence)

---

## 📖 Project Overview

The AI Career & Resume Intelligence Platform is a Python-based application designed to simplify resume evaluation and job matching.

Job seekers often find it difficult to determine whether their resumes align with specific job descriptions. Recruiters also need an efficient way to evaluate multiple resumes against a common set of job requirements.

This platform addresses these challenges through automated PDF text extraction, keyword-based skill identification, job requirement matching, profile scoring, bulk candidate screening, and career recommendations.

Users can analyze an individual resume or screen multiple resumes against a target job description through an interactive Streamlit interface.

## 🎯 Problem Statement

Traditional resume evaluation often involves manually comparing candidate resumes with job descriptions.

This process can make it difficult to:

- Identify missing technical and professional skills.
- Understand job-specific skill requirements.
- Evaluate resume-job alignment consistently.
- Review and compare multiple candidate profiles.
- Identify areas for resume improvement.
- Determine which skills candidates should develop.

The proposed platform provides an automated, application-based approach to resume analysis and candidate screening.

## 💡 Proposed Solution

The platform processes uploaded PDF resumes and compares extracted resume information with the target job description.

It generates structured analysis results, including:

- Extracted resume text.
- Detected technical and soft skills.
- Required job skills.
- Matching and missing skills.
- Weighted resume analysis score.
- Skill coverage and content quality indicators.
- Career improvement recommendations.
- Candidate rankings for bulk screening.
- Downloadable CSV and Excel reports.

## ✨ Key Features

### 1. 📄 Individual Resume Analysis

- Upload an individual PDF resume.
- Extract text from the uploaded document.
- Identify skills and relevant resume information.
- Compare resume skills with target job requirements.
- Display matching and missing skills.
- Generate an overall analysis score.
- Provide career improvement recommendations.

### 2. 🧠 Skill Extraction

Identifies technical and soft skills using a predefined JSON-based skill dictionary and text-matching logic.

Skill categories include:

- Programming Languages
- Data Science
- Machine Learning
- Web Development
- Databases
- Cloud Technologies
- Development Tools
- Soft Skills

### 3. 🎯 Job Description Analysis

- Accept a target job description.
- Identify relevant skills and requirements.
- Categorize extracted job skills.
- Prepare job requirements for resume comparison.

### 4. 🔍 Intelligent Skill Matching

Compares extracted resume skills against job requirements.

Identifies:

- Matching Skills
- Missing Skills
- Skill Gaps
- Skill Coverage

### 5. 📊 Resume Analysis Scoring

Calculates a weighted profile score using three components:

| Evaluation Component | Weight |
|---|---:|
| Job Skill Match | 50% |
| Skill Coverage | 25% |
| Content Quality | 25% |
| **Total** | **100%** |

The score is an application-generated indicator based on predefined evaluation logic. It is not an official ATS score or a validated recruitment assessment.

### 6. 👥 Bulk Resume Screening

- Upload multiple PDF resumes.
- Analyze candidates against a common job description.
- Calculate individual candidate scores.
- Classify candidates using application-defined eligibility criteria.
- Rank candidates based on their analysis scores.
- Compare candidate evaluation results.

### 7. 📥 Downloadable Reports

Export bulk screening results in:

- CSV format
- Excel (.xlsx) format

These reports help users review and compare candidate evaluation results.

### 8. 🚀 Career Recommendations

Provides recommendations based on identified skill gaps, including:

- Skills to acquire.
- Portfolio project suggestions.
- Resume improvement suggestions.
- Career development guidance.
- Interview preparation suggestions.

## ⚙️ How It Works

```text
             Resume PDF Upload
                     |
                     v
             PDF Text Extraction
                   (pypdf)
                     |
                     v
              Skill Extraction
               (JSON + Regex)
                     |
                     v
             Resume Skill Profile
                     |
                     |
Job Description ---> Job Skill Extraction
                     |
                     v
               Skill Matching
                     |
                     v
              Skill Gap Analysis
                     |
                     v
              Resume Scoring
                     |
                     v
           Career Recommendations
                     |
                     v
              Analysis Results
```

### Bulk Screening Workflow

```text
          Multiple PDF Resumes
                    |
                    v
           Resume Text Extraction
                    |
                    v
             Skill Extraction
                    |
                    v
         Compare with Job Description
                    |
                    v
            Candidate Evaluation
                    |
                    v
             Score Calculation
                    |
                    v
             Candidate Ranking
                    |
                    v
          CSV / Excel Report Export
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| pypdf | PDF text extraction |
| Pandas | Data processing and analysis |
| Regex | Text and skill matching |
| JSON | Skill dictionary and configuration |
| SQLite | Database support |
| OpenPyXL | Excel report generation |
| CSS | Custom user interface styling |
| Git & GitHub | Version control and source code management |
| Streamlit Community Cloud | Application deployment |

## 🏗️ Project Structure

```text
AI-Career-Resume-Intelligence/
│
├── app.py
│
├── assets/
│   └── style.css
│
├── components/
│
├── data/
│   └── skills.json
│
├── src/
│   ├── resume_parser.py
│   ├── skill_extractor.py
│   ├── job_matcher.py
│   ├── resume_scorer.py
│   ├── ai_recommender.py
│   └── database.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 💻 Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Git.
- Visual Studio Code or another Python IDE.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Subasakthi123/AI-Career-Resume-Intelligence.git
```

### Step 2: Navigate to the Project Folder

```bash
cd AI-Career-Resume-Intelligence
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

Windows PowerShell:

```bash
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
streamlit run app.py
```

The application will open in your browser, usually at:

```text
http://localhost:8501
```

## 🖥️ Application Modules

| Module | Description |
|---|---|
| Resume Parser | Extracts text from PDF resumes |
| Skill Extractor | Identifies skills using a predefined dictionary |
| Job Matcher | Compares resume skills with job requirements |
| Resume Scorer | Calculates the weighted analysis score |
| AI Recommender | Generates rule-based career recommendations |
| Database | Provides SQLite database support |
| Streamlit App | Integrates the modules into an interactive application |

## 📊 Evaluation and Testing

The application was tested using sample PDF resumes and target job descriptions.

Testing covered:

- Individual resume upload and analysis.
- PDF text extraction.
- Skill identification.
- Job description matching.
- Missing skill identification.
- Resume score calculation.
- Bulk resume screening.
- Candidate ranking.
- CSV report generation.
- Excel report generation.

Sample bulk screening results:

| Metric | Sample Result |
|---|---:|
| Total Candidates | 2 |
| Eligible | 1 |
| Not Eligible | 1 |
| Needs Review | 0 |

*These figures represent a sample test run, not general model performance or real recruitment outcomes.*

## ⚠️ Limitations

- Skill extraction currently relies on a predefined keyword-based dictionary.
- The matching process may not fully understand semantic relationships between skills.
- Scoring is based on predefined application logic and is not an official ATS or recruiter score.
- PDF text extraction may not work with scanned image-only documents without OCR.
- Eligibility classifications use application-defined thresholds and should not be treated as hiring decisions.
- Recommendations are intended for career guidance and self-improvement.

## 🔮 Future Enhancements

- Integrate NLP-based semantic skill matching.
- Add OCR support for scanned PDF resumes.
- Improve contextual understanding of job descriptions.
- Introduce advanced candidate analytics and visualizations.
- Add resume section-wise evaluation.
- Develop more personalized learning roadmaps.
- Add support for additional document formats.
- Improve recommendation quality using machine learning.

## 🔐 Privacy and Responsible Usage

- Use sample or authorized resumes during testing.
- Avoid uploading confidential candidate information without permission.
- Treat scores and recommendations as decision-support information only.
- Do not use automated scores as the sole basis for recruitment decisions.

## 👩‍💻 Developed By

**M. Subasakthi**

B.Tech – Artificial Intelligence and Data Science

V.S.B. College of Engineering Technical Campus, Coimbatore

GitHub: [Subasakthi123](https://github.com/Subasakthi123)

LinkedIn: [Subasakthi Mohanraj](https://www.linkedin.com/)

## ⭐ Acknowledgement

This project was developed as an individual academic and portfolio project to explore Python application development, resume processing, data analysis, skill matching, and interactive web application deployment.

---

<p align="center">
  <b>AI Career & Resume Intelligence Platform</b><br>
  Turning Resume Data into Career Insights.
</p>
