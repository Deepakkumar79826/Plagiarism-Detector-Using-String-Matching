# 🚀 Plagiarism Detector Using String Matching Algorithms

A Data Structures & Algorithms (DSA) based plagiarism detection system that identifies copied content between text documents using classic string matching algorithms such as **Naive Search**, **Knuth-Morris-Pratt (KMP)**, and **Rabin-Karp**.

This project demonstrates practical applications of string processing, hashing, pattern matching, file handling, and similarity analysis in academic integrity systems.

---

## 📌 Project Overview

Plagiarism detection is widely used in educational institutions, publishing platforms, content management systems, and EdTech applications to identify duplicated or copied content.

This project compares two text documents, finds matching content using efficient string matching algorithms, calculates a similarity percentage, and generates a plagiarism report.

---

## 🎯 Problem Statement

Manual plagiarism detection is time-consuming and inefficient for large documents.

The objective of this project is to:

* Read text documents
* Preprocess textual data
* Detect matching sentences and phrases
* Calculate document similarity
* Generate a plagiarism report
* Demonstrate real-world usage of DSA concepts

---

## ✨ Features

✅ Text File Comparison

✅ Text Preprocessing

✅ Sentence Tokenization

✅ Naive String Matching

✅ KMP Algorithm Implementation

✅ Rabin-Karp Algorithm Implementation

✅ Similarity Percentage Calculation

✅ Matched Content Extraction

✅ Report Generation

✅ Command Line Interface (CLI)

---

## 🧠 DSA Concepts Used

| Concept             | Usage                   |
| ------------------- | ----------------------- |
| Strings             | Text Processing         |
| Arrays              | Character Storage       |
| Hashing             | Rabin-Karp              |
| Sliding Window      | Rolling Hash            |
| Pattern Matching    | Core Detection Logic    |
| Sets                | Duplicate Match Removal |
| Dictionaries        | Frequency Tracking      |
| Complexity Analysis | Algorithm Comparison    |

---

## ⚙️ Algorithms Implemented

### 1. Naive String Matching

The simplest pattern matching approach.

**Time Complexity:**
O(n × m)

**Space Complexity:**
O(1)

---

### 2. Knuth-Morris-Pratt (KMP)

Uses an LPS (Longest Prefix Suffix) array to avoid redundant comparisons.

**Time Complexity:**
O(n + m)

**Space Complexity:**
O(m)

---

### 3. Rabin-Karp

Uses rolling hash and sliding window techniques for efficient pattern searching.

**Average Complexity:**
O(n + m)

**Worst Case:**
O(n × m)

**Space Complexity:**
O(1)

---

## 🏗️ Project Architecture

```text
Input Documents
       │
       ▼
Document Reader
       │
       ▼
Text Preprocessing
       │
       ▼
Sentence Extraction
       │
       ▼
String Matching Algorithms
(Naive / KMP / Rabin-Karp)
       │
       ▼
Matched Content Detection
       │
       ▼
Similarity Calculation
       │
       ▼
Plagiarism Percentage
       │
       ▼
Report Generation
```

---

## 📂 Project Structure

```text
Plagiarism-Detector-Using-String-Matching/
│
├── documents/
│   ├── original.txt
│   └── submitted.txt
│
├── src/
│   ├── file_handler.py
│   ├── preprocess.py
│   ├── naive.py
│   ├── kmp.py
│   ├── rabin_karp.py
│   └── similarity.py
│
├── outputs/
│   └── report.txt
│
├── reports/
│   └── project_report.md
│
├── docs/
│   └── algorithm_analysis.md
│
├── images/
│
├── README.md
├── requirements.txt
├── .gitignore
└── main.py
```

---

## 🔧 Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Plagiarism-Detector-Using-String-Matching.git

cd Plagiarism-Detector-Using-String-Matching
```

### Create Virtual Environment

#### Windows

```bash
python -m venv venv

venv\Scripts\activate
```

#### Linux / Mac

```bash
python3 -m venv venv

source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

```bash
python main.py
```

---

## 📄 Sample Input

### original.txt

```text
Python is a powerful language.
Data structures are important.
Algorithms solve problems.
```

### submitted.txt

```text
Python is a powerful language.
Algorithms solve problems.
Machine learning is popular.
```

---

## 📊 Sample Output

```text
PLAGIARISM REPORT
--------------------------------

Similarity: 66.67%

Matched Sentences:

Python is a powerful language

Algorithms solve problems

Report Saved Successfully
```

---

## 📈 Similarity Formula

```text
Similarity Percentage

=
(Number of Matched Sentences
 /
 Total Original Sentences)

× 100
```

---

## 📷 Screenshots

Add screenshots inside the images folder.

### Recommended Screenshots

* Project Folder Structure
* Original Document
* Submitted Document
* Text Preprocessing Output
* Naive Matching Result
* KMP Result
* Rabin-Karp Result
* Similarity Percentage
* Final Report
* GitHub Repository Homepage
* Commit History

Example:

```markdown
![Folder Structure](images/folder_structure.png)

![Output](images/plagiarism_report.png)
```

---

## 🚀 Future Enhancements

* PDF File Support
* DOCX File Support
* Flask Web Application
* Drag and Drop Upload
* Database Integration
* NLP-Based Similarity Detection
* Semantic Plagiarism Detection
* AI-Powered Content Analysis
* Multi-Document Comparison
* HTML/PDF Report Generation

---

## 🎓 Learning Outcomes

By completing this project, you will learn:

* String Matching Algorithms
* KMP Algorithm
* Rabin-Karp Algorithm
* Hashing Techniques
* Sliding Window Concepts
* File Handling in Python
* Report Generation
* Software Project Structuring
* Git & GitHub Workflow
* DSA-Based Problem Solving

---

## 💼 Resume Description

**Plagiarism Detector Using String Matching Algorithms**

Developed a DSA-based plagiarism detection system using Naive Search, KMP, and Rabin-Karp algorithms to compare text documents, calculate similarity scores, identify copied content, and generate plagiarism reports using optimized pattern matching techniques.

---

## 🎤 Interview Highlights

### Explain Your Project

"I developed a plagiarism detection system using classical string matching algorithms such as Naive Search, KMP, and Rabin-Karp. The system reads text documents, preprocesses content, detects matching phrases and sentences, calculates similarity scores, and generates plagiarism reports. This project helped me apply concepts like hashing, pattern matching, sliding windows, and complexity optimization in a real-world use case."

---

## 👨‍💻 Author

Deepak Kumar

B.Tech Student | DSA Enthusiast | Python Developer | Backend Developer | Problem Solver

---

## ⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the repository

🛠️ Contribute improvements

📢 Share with others

---

### Built with Python, DSA, and String Matching Algorithms 🚀
