# Automated Resume Screening Tool

An educational NLP-based prototype that extracts text from resumes, compares it with a job description, identifies matching and missing skills, and generates a candidate ranking report.

## Features

- Extracts text from PDF, DOCX, and TXT resumes.
- Cleans and preprocesses extracted text.
- Uses TF-IDF and cosine similarity for text comparison.
- Identifies matching and missing required skills.
- Calculates experimental skill coverage and combined scores.
- Ranks sample resumes.
- Exports ranking results to CSV.
- Provides a FastAPI backend.
- Includes a Next.js dashboard.

## Technologies Used

- Python
- Pandas and NumPy
- Scikit-learn
- PDFPlumber
- Python-docx
- FastAPI
- Uvicorn
- Next.js
- React
- TypeScript
- Tailwind CSS

## Project Structure

```text
Automated-Resume-Screening-Tool/
├── resumes/
├── data/
├── src/
├── outputs/
├── images/
├── docs/
├── api/
├── apps/
│   └── web/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## How It Works

1. Reads a job description and required skills.
2. Extracts text from sample resumes.
3. Cleans and preprocesses the text.
4. Calculates TF-IDF cosine similarity.
5. Identifies matching and missing skills.
6. Calculates skill coverage and a combined prototype score.
7. Ranks candidates and displays results.

## Dashboard Preview

![Automated Resume Screening Dashboard](images/resume_screening_results.png)

## How to Run

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Automated-Resume-Screening-Tool
```

### 2. Set up Python

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Run the Python pipeline

```bash
python main.py
```

### 4. Start the FastAPI backend

```bash
python -m uvicorn api.app:app --reload
```

Open http://127.0.0.1:8000/docs to explore the API.

### 5. Start the Next.js frontend

Open a second terminal:

```bash
cd apps/web
npm install
npm run dev
```

Open http://localhost:3000 to access the dashboard.

## Output

The Python pipeline generates:

`outputs/candidate_ranking.csv`

The dashboard displays similarity, skill coverage, prototype scores, and matching or missing skills.

## Limitations

- TF-IDF measures text similarity, not actual candidate ability.
- Skill matching uses simple text matching and may produce false positives.
- Experience is not independently verified or quantified.
- API job data is stored in memory and is lost when the backend restarts.
- This prototype does not include production authentication, persistence, or security controls.

## Disclaimer

This project is intended for educational and demonstration purposes only. Its scores are experimental indicators, not validated measures of candidate quality. It must not be used to make hiring decisions. Use fictional sample resumes only.