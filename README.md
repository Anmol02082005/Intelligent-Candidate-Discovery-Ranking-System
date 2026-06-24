# 🤖 Intelligent Candidate Discovery & Ranking System

## 📌 Problem Statement

Recruiters often go through hundreds of profiles and still miss highly suitable candidates because traditional keyword-based filters fail to understand the actual requirements of a job role and the complete capabilities of candidates.

This project builds an AI-powered recruitment assistant that ranks candidates the way a great recruiter would—by understanding context, experience, skills, and behavioral signals instead of simply matching keywords.

---

## 🚀 Solution Overview

The Intelligent Candidate Discovery & Ranking System uses Natural Language Processing (NLP), Sentence Transformers, Semantic Search, and Hybrid AI Scoring to identify the most relevant candidates for a given job description.

The system:

* Understands Job Descriptions semantically
* Extracts skills and experience requirements
* Searches through 100,000 candidate profiles using vector embeddings
* Evaluates skills, career history, and behavioral signals
* Generates explainable recommendations
* Produces a recruiter-friendly ranked shortlist

---

## 🏗️ System Architecture

Job Description (.docx)
↓
JD Understanding
↓
Search Text Builder
↓
Sentence Transformer Embeddings
↓
FAISS Semantic Search
↓
Top Candidate Retrieval
↓
Hybrid Re-ranking Engine
↓
Explainable Recommendations
↓
Streamlit Dashboard & CSV Output

---

## ✨ Features

* Semantic understanding of job descriptions
* Candidate embeddings using Sentence Transformers
* Fast similarity search using FAISS
* Hybrid ranking based on multiple candidate signals
* Explainable AI recommendations
* Interactive Streamlit dashboard
* Scalable architecture for 100,000+ candidate profiles

---

## 🧠 Technologies Used

### Programming Language

* Python

### AI & Machine Learning

* Sentence Transformers
* Natural Language Processing (NLP)
* Semantic Search
* Vector Embeddings

### Search & Ranking

* FAISS
* Hybrid Scoring Engine

### Data Processing

* Pandas
* NumPy

### Dashboard

* Streamlit

---

## 📂 Project Structure

Intelligent-Candidate-Discovery/
│
├── app.py
├── main.py
├── requirements.txt
├── README.md
│
├── data/
│ ├── raw/
│ ├── processed/
│ └── outputs/
│
├── src/
│ ├── loaders/
│ ├── parsers/
│ ├── extractors/
│ ├── embeddings/
│ └── scoring/
│
└── screenshots/

---

## ⚙️ Installation

cd intelligent-candidate-discovery-ranking

### Create Virtual Environment

python -m venv venv

### Activate Environment

Windows:

venv\Scripts\activate

### Install Dependencies

pip install -r requirements.txt

---

## ▶️ Run Candidate Ranking Pipeline

python main.py

Output:

data/outputs/submission.csv

---

## ▶️ Launch Dashboard

streamlit run app.py

Dashboard URL:

http://localhost:8501

---

## 📊 Hybrid Ranking Strategy

Final Score is computed using:

Final Score =
60% Hybrid Score +
20% Behavioral Score +
20% Role Fit Score

The Hybrid Score considers:

* Semantic similarity
* Skill matching
* Experience matching
* Career history
* AI-related job titles
* Open-to-work signals
* Recruiter response signals

---

## 📈 Example Output

| Rank | Candidate ID | Score  |
| ---- | ------------ | ------ |
| 1    | CAND_0077337 | 1.5862 |
| 2    | CAND_0079387 | 1.5762 |
| 3    | CAND_0088025 | 1.5539 |

The system also generates explanations for recommendations.

Example:

"Staff Machine Learning Engineer with 7 years of experience and strong Retrieval and NLP expertise."

---

## 📸 Dashboard Features

* Candidate ranking statistics
* Top candidate leaderboard
* Score distribution charts
* Candidate inspector
* Explainable recommendations
* CSV download support

---

## 🎯 Scalability

The system efficiently processes:

* 100,000 candidate profiles
* Semantic vector search using FAISS
* Persistent embeddings and cached indexes
* Near real-time candidate retrieval

---

## 🔮 Future Improvements

* LLM-based candidate explanations
* Multi-job comparison
* Resume upload support
* Advanced recruiter analytics
* Recommendation feedback loop
* Real-time ranking updates

---

## 👨‍💻 Developed For

The Data & AI Challenge – India Run Hackathon

"Build something real. Make hiring smarter."

---

## 📄 License

This project is licensed under the MIT License.

