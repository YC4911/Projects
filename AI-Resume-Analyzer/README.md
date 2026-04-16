# 🤖 AI Resume Analyzer

An intelligent Resume Analyzer that uses Natural Language Processing (NLP) to compare resumes with a job description and rank them based on relevance.

## 🚀 Features

- Upload multiple resumes (PDF/DOCX)
- Uses TF-IDF Vectorization
- Calculates Cosine Similarity
- Ranks resumes based on job description match
- Fast and efficient processing
- Displays similarity scores

## 🛠️ Tech Stack

- Python
- Scikit-learn
- NLTK
- PyPDF2
- python-docx
- Streamlit

## 📂 Project Structure

AI-Resume-Analyzer/
│── resumes/               
│── app.py                 
│── analyzer.py            
│── requirements.txt       
│── README.md              

## ⚙️ Installation

1. Clone the repository:
git clone https://github.com/your-username/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer

2. Create virtual environment (optional):
python -m venv .venv
.venv\Scripts\activate

3. Install dependencies:
pip install -r requirements.txt

## ▶️ How to Run

Run Streamlit app:
streamlit run app.py

OR run Python script:
python analyzer.py

## 🧪 How It Works

1. Extracts text from resumes (PDF/DOCX)
2. Converts text into vectors using TF-IDF
3. Compares resumes with job description
4. Calculates similarity using cosine similarity
5. Ranks resumes based on score

## 📌 Example Job Description

Looking for a Python developer with knowledge of machine learning, NLP, and data analysis.

## 📊 Output Example

Resume1.pdf → 0.82  
Resume2.pdf → 0.67  
Resume3.pdf → 0.45  

## 🎯 Use Cases

- Resume screening for recruiters
- Students improving resumes
- HR automation

## 🔮 Future Improvements

- Keyword highlighting
- Better scoring algorithm
- Deep learning integration
- Resume feedback system

## 👨‍💻 Author

Yash Chavan

## ⭐ Contribute

Feel free to fork and improve this project.