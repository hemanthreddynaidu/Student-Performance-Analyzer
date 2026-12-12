# 🎓 Student Performance Analyzer

An interactive student performance analytics dashboard built using Python, Streamlit, Machine Learning, and Data Visualization.

## 📌 Project Overview

The Student Performance Analyzer is a data-driven application designed to analyze student academic performance, identify students who may be at academic risk, and provide actionable recommendations for improvement.

The application transforms student academic data into meaningful visual insights through interactive dashboards, performance analytics, and machine learning-based risk assessment.

## 🎯 Key Features

- **Interactive Dashboard:** Displays an overview of student performance and academic statistics.
- **Performance Analytics:** Visualizes GPA, course grades, attendance, and other academic indicators.
- **Academic Recommendations:** Generates personalized suggestions based on student performance.
- **Student Directory:** Allows users to explore and filter student records.
- **Student Profile:** Displays individual student academic information and risk assessment.
- **At-Risk Student Identification:** Identifies students categorized into High, Medium, and Low academic risk levels.
- **AI-Based Risk Analysis:** Uses a machine learning model to estimate academic risk.
- **PDF Student Reports:** Generates downloadable PDF reports containing student performance details and recommendations.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| Streamlit | Interactive web application |
| Plotly | Interactive data visualization |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Joblib | Model saving and loading |
| ReportLab | PDF report generation |

## 📊 Dataset Information

The project uses a student management dataset containing 1,545 student records and 15 features.

Some important attributes include:

- Student ID
- Age
- Gender
- Major
- GPA
- Course Load
- Average Course Grade
- Attendance Rate
- Enrollment Status
- LMS Logins
- Assignment Submission Rate
- Forum Participation
- Video Completion Rate
- Academic Risk Level

## 🧠 Machine Learning

A machine learning model is used to estimate student academic risk based on available academic and engagement-related features.

The application displays risk assessments and helps identify students who may benefit from additional academic support.

## 📁 Project Structure

```text
Student_Performance_Analyzer/
│
├── dataset/
│   └── college_student_management_data.csv
│
├── models/
│   └── risk_model.joblib
│
├── reports/
│
├── src/
│   └── data_analysis.py
│
├── app.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/hemanthreddynaidu/Student-Performance-Analyzer.git
```

### 2. Navigate to the Project Folder

```bash
cd Student-Performance-Analyzer
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your web browser.

## 💡 Project Objective

The main objective of this project is to demonstrate how data analytics and machine learning can be applied to educational data to understand academic performance, identify potential academic risks, and support data-driven academic improvement.

## 👨‍💻 Developer

**Naidu Hemanth Reddy**

B.Tech – Computer Science and Engineering (AI & ML)

2025–2029

## 📌 Future Enhancements

- Integration of additional student datasets.
- Improved machine learning model evaluation.
- Advanced academic performance prediction.
- More detailed student progress tracking.
- Deployment as a publicly accessible web application.

---

⭐ If you find this project interesting, consider giving this repository a star!
