import streamlit as st
import pandas as pd
import plotly.express as px
import joblib
import io

from pathlib import Path
from html import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Student Performance Analyzer",
    page_icon="🎓",
    layout="wide"
)

# =====================================================
# PROFESSIONAL COLOUR THEME - UPDATED
# =====================================================

px.defaults.template = "plotly_white"

px.defaults.color_discrete_sequence = [
    "#2563EB",
    "#0D9488",
    "#8B5CF6",
    "#F59E0B",
    "#E11D48",
    "#64748B"
]

st.markdown("""
<style>

    /* =========================================
       MAIN PAGE BACKGROUND AND TEXT
    ========================================= */

    .stApp {
        background-color: #F5F7FB !important;
        color: #172554 !important;
    }

    [data-testid="stAppViewContainer"] {
        background-color: #F5F7FB !important;
    }

    [data-testid="stAppViewContainer"] > .main {
        background-color: #F5F7FB !important;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    /* =========================================
       HEADINGS
    ========================================= */

    h1, h2, h3, h4, h5, h6 {
        color: #172554 !important;
        font-weight: 700 !important;
    }

    /* =========================================
       NORMAL TEXT
    ========================================= */

    p, label, li {
        color: #1E293B !important;
    }

    [data-testid="stMarkdownContainer"] p {
        color: #1E293B !important;
    }

    [data-testid="stCaptionContainer"] {
        color: #475569 !important;
    }

    [data-testid="stCaptionContainer"] p {
        color: #475569 !important;
    }

    /* =========================================
       SIDEBAR
    ========================================= */

    section[data-testid="stSidebar"] {
        background-color: #172554 !important;
    }

    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3,
    section[data-testid="stSidebar"] p,
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] span,
    section[data-testid="stSidebar"] .stMarkdown {
        color: #FFFFFF !important;
    }

    section[data-testid="stSidebar"] hr {
        border-color: #64748B !important;
    }

    /* =========================================
       SIDEBAR DROPDOWN
    ========================================= */

    section[data-testid="stSidebar"] [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border: 1px solid #CBD5E1 !important;
    }

    section[data-testid="stSidebar"] [data-baseweb="select"] input {
        color: #172554 !important;
        -webkit-text-fill-color: #172554 !important;
    }

    section[data-testid="stSidebar"] [data-baseweb="select"] div,
    section[data-testid="stSidebar"] [data-baseweb="select"] span {
        color: #172554 !important;
    }

    section[data-testid="stSidebar"] [data-baseweb="select"] svg {
        fill: #172554 !important;
        color: #172554 !important;
    }

    /* DROPDOWN OPTIONS */

    [role="listbox"] {
        background-color: #FFFFFF !important;
    }

    [role="option"] {
        background-color: #FFFFFF !important;
        color: #172554 !important;
    }

    [role="option"] * {
        color: #172554 !important;
    }

    [role="option"]:hover {
        background-color: #DBEAFE !important;
    }

    /* =========================================
       METRIC CARDS
    ========================================= */

    [data-testid="stMetric"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0 !important;
        border-left: 4px solid #2563EB !important;
        padding: 16px 18px !important;
        border-radius: 12px !important;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.05);
    }

    [data-testid="stMetricLabel"],
    [data-testid="stMetricLabel"] * {
        color: #475569 !important;
        font-weight: 600 !important;
    }

    [data-testid="stMetricValue"],
    [data-testid="stMetricValue"] * {
        color: #172554 !important;
        font-weight: 700 !important;
    }

    [data-testid="stMetricDelta"] {
        color: #334155 !important;
    }

    /* =========================================
       BUTTONS
    ========================================= */

    .stButton > button,
    .stDownloadButton > button {
        background-color: #2563EB !important;
        color: #FFFFFF !important;
        border: 1px solid #2563EB !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        padding: 0.45rem 1rem !important;
    }

    .stButton > button *,
    .stDownloadButton > button * {
        color: #FFFFFF !important;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {
        background-color: #1D4ED8 !important;
        border-color: #1D4ED8 !important;
    }

    /* =========================================
       INPUT FIELDS
    ========================================= */

    [data-baseweb="input"] > div,
    [data-baseweb="textarea"] > div,
    [data-baseweb="select"] > div {
        background-color: #FFFFFF !important;
        border-color: #CBD5E1 !important;
        border-radius: 8px !important;
    }

    [data-baseweb="input"] input,
    [data-baseweb="textarea"] textarea {
        color: #172554 !important;
        -webkit-text-fill-color: #172554 !important;
    }

    /* =========================================
       SELECTBOX TEXT
    ========================================= */

    [data-baseweb="select"] input {
        color: #172554 !important;
        -webkit-text-fill-color: #172554 !important;
    }

    /* =========================================
       TABLES
    ========================================= */

    [data-testid="stDataFrame"],
    [data-testid="stTable"] {
        background-color: #FFFFFF !important;
        border: 1px solid #E2E8F0 !important;
        border-radius: 10px !important;
        overflow: hidden;
    }

    /* =========================================
       IMPORTANT FIX:
       EXPLANATION BOXES / st.info
    ========================================= */

    [data-testid="stAlert"] {
        background-color: #E8F1FF !important;
        border: 1px solid #BFDBFE !important;
        border-left: 5px solid #2563EB !important;
        border-radius: 10px !important;
        padding: 14px 16px !important;
    }

    [data-testid="stAlert"] p,
    [data-testid="stAlert"] div,
    [data-testid="stAlert"] span,
    [data-testid="stAlert"] label,
    [data-testid="stAlert"] strong,
    [data-testid="stAlert"] li {
        color: #172554 !important;
        -webkit-text-fill-color: #172554 !important;
    }

    [data-testid="stAlert"] [data-testid="stMarkdownContainer"] p {
        color: #172554 !important;
        -webkit-text-fill-color: #172554 !important;
        font-weight: 500 !important;
        line-height: 1.7 !important;
    }

    [data-testid="stAlert"] svg {
        color: #2563EB !important;
        fill: #2563EB !important;
    }

    /* =========================================
       SUCCESS / WARNING / ERROR BOXES
    ========================================= */

    [data-testid="stAlert"][kind="success"] {
        background-color: #DCFCE7 !important;
    }

    [data-testid="stAlert"][kind="warning"] {
        background-color: #FEF3C7 !important;
    }

    [data-testid="stAlert"][kind="error"] {
        background-color: #FEE2E2 !important;
    }

    /* =========================================
       DIVIDERS
    ========================================= */

    hr {
        border-color: #CBD5E1 !important;
    }

</style>
""", unsafe_allow_html=True)


BASE_DIR = Path(__file__).parent

DATA_PATH = BASE_DIR / "dataset" / "college_student_management_data.csv"
MODEL_PATH = BASE_DIR / "models" / "risk_model.joblib"


# =====================================================
# LOAD DATASET
# =====================================================

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)


try:
    df = load_data()

except FileNotFoundError:
    st.error("Dataset not found. Check your dataset folder.")
    st.stop()

except Exception as e:
    st.error(f"Dataset loading error: {e}")
    st.stop()


# =====================================================
# LOAD MACHINE LEARNING MODEL
# =====================================================

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)


try:
    risk_model = load_model()

except Exception as e:
    st.error(f"Unable to load ML model: {e}")
    st.stop()


# =====================================================
# REQUIRED FEATURES
# =====================================================

features = [
    "age",
    "gender",
    "major",
    "GPA",
    "course_load",
    "avg_course_grade",
    "attendance_rate",
    "lms_logins_past_month",
    "avg_session_duration_minutes",
    "assignment_submission_rate",
    "forum_participation_count",
    "video_completion_rate"
]


# =====================================================
# ACADEMIC RECOMMENDATION FUNCTION
# =====================================================

def generate_recommendations(student):

    recommendations = []

    if student["attendance_rate"] < 0.75:
        recommendations.append(
            "Improve class attendance and aim to maintain "
            "at least 75% attendance."
        )

    if student["GPA"] < 2.5:
        recommendations.append(
            "Follow a structured study schedule and seek "
            "academic guidance to improve GPA."
        )

    if student["avg_course_grade"] < 60:
        recommendations.append(
            "Focus on understanding course concepts and "
            "practice regularly to improve grades."
        )

    if student["assignment_submission_rate"] < 0.75:
        recommendations.append(
            "Complete pending assignments and submit work "
            "before the deadlines."
        )

    if student["video_completion_rate"] < 0.60:
        recommendations.append(
            "Complete pending learning videos and revise "
            "the topics covered."
        )

    if student["lms_logins_past_month"] < 5:
        recommendations.append(
            "Use the Learning Management System regularly "
            "to access learning materials and updates."
        )

    if student["forum_participation_count"] < 2:
        recommendations.append(
            "Participate in academic discussions and "
            "interact with classmates and instructors."
        )

    if not recommendations:
        recommendations.append(
            "The student meets the selected performance "
            "thresholds. Continue maintaining consistent "
            "academic habits."
        )

    return recommendations


# =====================================================
# SUPPORT PRIORITY FUNCTION
# =====================================================

def determine_priority(student, recommendations):

    issue_count = len(recommendations)

    if (
        student["risk_level"] == "High"
        or issue_count >= 3
    ):
        return "High"

    elif (
        student["risk_level"] == "Medium"
        or issue_count >= 1
    ):
        return "Medium"

    return "Low"


# =====================================================
# GENERATE RECOMMENDATION DATA
# =====================================================

@st.cache_data
def create_recommendation_data(data):

    results = []

    for _, student in data.iterrows():

        recommendations = generate_recommendations(student)

        priority = determine_priority(
            student,
            recommendations
        )

        results.append({
            "student_id": student["student_id"],
            "major": student["major"],
            "GPA": student["GPA"],
            "attendance_rate": student["attendance_rate"] * 100,
            "risk_level": student["risk_level"],
            "support_priority": priority,
            "issues_identified": len(recommendations),
            "recommendations": " | ".join(recommendations)
        })

    return pd.DataFrame(results)


recommendation_df = create_recommendation_data(df)


# =====================================================
# PDF STUDENT REPORT GENERATOR
# =====================================================

def generate_student_pdf(student, prediction):

    buffer = io.BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "STUDENT PERFORMANCE REPORT",
            styles["Title"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            f"<b>Student ID:</b> {escape(str(student['student_id']))}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            "ACADEMIC DETAILS",
            styles["Heading2"]
        )
    )

    academic_data = [
        ["Academic Metric", "Value"],
        ["Major", str(student["major"])],
        ["GPA", f"{student['GPA']:.2f}"],
        ["Average Course Grade", f"{student['avg_course_grade']:.2f}%"],
        ["Attendance", f"{student['attendance_rate'] * 100:.2f}%"],
        [
            "Assignment Submission",
            f"{student['assignment_submission_rate'] * 100:.2f}%"
        ],
        [
            "Video Completion",
            f"{student['video_completion_rate'] * 100:.2f}%"
        ],
        ["LMS Logins", str(student["lms_logins_past_month"])],
        [
            "Forum Participation",
            str(student["forum_participation_count"])
        ]
    ]

    academic_table = Table(
        academic_data,
        colWidths=[250, 200]
    )

    academic_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("PADDING", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE")
        ])
    )

    story.append(academic_table)

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "RISK ASSESSMENT",
            styles["Heading2"]
        )
    )

    story.append(
        Paragraph(
            f"<b>Dataset Risk Level:</b> "
            f"{escape(str(student['risk_level']))}",
            styles["Normal"]
        )
    )

    story.append(
        Paragraph(
            f"<b>ML Model Estimated Risk:</b> "
            f"{escape(str(prediction))}",
            styles["Normal"]
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "ACADEMIC SUPPORT RECOMMENDATIONS",
            styles["Heading2"]
        )
    )

    recommendations = generate_recommendations(student)

    for number, recommendation in enumerate(
        recommendations,
        start=1
    ):

        story.append(
            Paragraph(
                f"{number}. {escape(recommendation)}",
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 8))

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Note: This report provides data-driven academic insights "
            "and support suggestions. Model estimates and recommendation "
            "thresholds are not validated predictions of future academic "
            "failure.",
            styles["Italic"]
        )
    )

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()


# =====================================================
# APPLICATION TITLE
# =====================================================

st.title("🎓 Student Performance Analyzer")

st.caption(
    "An interactive academic analytics and "
    "machine learning-based risk assessment system"
)


# =====================================================
# SIDEBAR NAVIGATION
# =====================================================

st.sidebar.title("Navigation")

page = st.sidebar.selectbox(
    "Choose a Page",
    [
        "Dashboard",
        "Performance Analytics",
        "Academic Recommendations",
        "Student Directory",
        "Student Profile",
        "At-Risk Students",
        "AI Risk Analysis"
    ]
)


# =====================================================
# DASHBOARD
# =====================================================

if page == "Dashboard":

    st.header("📊 College Performance Dashboard")

    total_students = len(df)
    avg_gpa = df["GPA"].mean()
    avg_grade = df["avg_course_grade"].mean()
    avg_attendance = df["attendance_rate"].mean() * 100

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Students", f"{total_students:,}")
    col2.metric("Average GPA", f"{avg_gpa:.2f}")
    col3.metric("Average Course Grade", f"{avg_grade:.2f}%")
    col4.metric("Average Attendance", f"{avg_attendance:.2f}%")

    st.divider()

    st.subheader("Academic Risk Distribution")

    risk_counts = df["risk_level"].value_counts().reset_index()
    risk_counts.columns = ["Risk Level", "Students"]

    fig_risk = px.pie(
        risk_counts,
        names="Risk Level",
        values="Students",
        hole=0.45,
        title="Students by Academic Risk"
    )

    st.plotly_chart(fig_risk, use_container_width=True)

    st.info(
        "What does this graph tell us? "
        "It shows how many students belong to High, Medium, "
        "and Low academic risk categories."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Students by Major")

        major_counts = df["major"].value_counts().reset_index()
        major_counts.columns = ["Major", "Students"]

        fig_major = px.bar(
            major_counts,
            x="Major",
            y="Students",
            title="Student Distribution by Major"
        )

        st.plotly_chart(fig_major, use_container_width=True)

        st.info(
            "What does this graph tell us? "
            "It compares the number of students enrolled "
            "in each academic major."
        )

    with col2:

        st.subheader("Enrollment Status")

        enrollment_counts = (
            df["enrollment_status"]
            .value_counts()
            .reset_index()
        )

        enrollment_counts.columns = ["Status", "Students"]

        fig_enrollment = px.bar(
            enrollment_counts,
            x="Status",
            y="Students",
            title="Students by Enrollment Status"
        )

        st.plotly_chart(fig_enrollment, use_container_width=True)

        st.info(
            "What does this graph tell us? "
            "It displays the number of students who are Active, "
            "Graduated, or on Leave."
        )

    st.subheader("GPA Distribution")

    fig_gpa = px.histogram(
        df,
        x="GPA",
        nbins=20,
        title="Distribution of Student GPA"
    )

    st.plotly_chart(fig_gpa, use_container_width=True)

    st.info(
        "What does this graph tell us? "
        "It shows how student GPA scores are distributed "
        "across the dataset."
    )


# =====================================================
# PERFORMANCE ANALYTICS
# =====================================================

elif page == "Performance Analytics":

    st.header("📈 Student Performance Analytics")

    st.write(
        "Explore academic performance patterns, "
        "attendance trends, grades, and student distribution."
    )

    st.divider()

    st.subheader("1. Academic Performance Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Average GPA", f"{df['GPA'].mean():.2f}")

    col2.metric(
        "Average Course Grade",
        f"{df['avg_course_grade'].mean():.2f}%"
    )

    col3.metric(
        "Average Attendance",
        f"{df['attendance_rate'].mean() * 100:.2f}%"
    )

    st.divider()

    st.subheader("2. GPA Distribution")

    fig_gpa = px.histogram(
        df,
        x="GPA",
        nbins=25,
        title="Distribution of Student GPA"
    )

    st.plotly_chart(fig_gpa, use_container_width=True)

    st.info(
        "What does this graph tell us? "
        "It shows how student GPA scores are spread across "
        "the dataset. It helps identify common GPA ranges."
    )

    st.subheader("3. Course Grade Analysis")

    fig_grade = px.histogram(
        df,
        x="avg_course_grade",
        nbins=25,
        title="Distribution of Course Grades"
    )

    st.plotly_chart(fig_grade, use_container_width=True)

    st.info(
        "What does this graph tell us? "
        "It shows the distribution of average course grades "
        "and helps us understand students' overall course performance."
    )

    st.divider()

    st.subheader("4. Attendance Analysis")

    attendance_df = df.copy()

    attendance_df["Attendance Percentage"] = (
        attendance_df["attendance_rate"] * 100
    )

    fig_attendance = px.histogram(
        attendance_df,
        x="Attendance Percentage",
        nbins=20,
        title="Student Attendance Distribution"
    )

    st.plotly_chart(fig_attendance, use_container_width=True)

    st.info(
        "What does this graph tell us? "
        "It shows how student attendance percentages are distributed. "
        "It helps identify common attendance ranges."
    )

    st.subheader("5. GPA vs Attendance Relationship")

    fig_relationship = px.scatter(
        attendance_df,
        x="Attendance Percentage",
        y="GPA",
        color="risk_level",
        hover_data=["student_id", "major"],
        title="Relationship Between GPA and Attendance"
    )

    st.plotly_chart(fig_relationship, use_container_width=True)

    st.info(
        "What does this graph tell us? "
        "Each dot represents one student. It compares attendance "
        "percentage with GPA. The colours represent academic risk "
        "categories. It helps explore whether attendance and GPA "
        "are related in this dataset."
    )

    st.divider()

    st.subheader("6. Student Distribution by Major")

    major_data = df["major"].value_counts().reset_index()
    major_data.columns = ["Major", "Students"]

    fig_major = px.bar(
        major_data,
        x="Major",
        y="Students",
        text="Students",
        title="Students Across Different Majors"
    )

    st.plotly_chart(fig_major, use_container_width=True)

    st.info(
        "What does this graph tell us? "
        "It compares student counts across different academic majors. "
        "Taller bars represent majors with more students."
    )

    st.subheader("7. Enrollment Status Analysis")

    enrollment_data = (
        df["enrollment_status"]
        .value_counts()
        .reset_index()
    )

    enrollment_data.columns = ["Status", "Students"]

    fig_enrollment = px.pie(
        enrollment_data,
        names="Status",
        values="Students",
        hole=0.4,
        title="Student Enrollment Distribution"
    )

    st.plotly_chart(fig_enrollment, use_container_width=True)

    st.info(
        "What does this graph tell us? "
        "It shows the proportion of students who are Active, "
        "Graduated, or on Leave."
    )

    st.subheader("8. Academic Risk Distribution")

    risk_data = df["risk_level"].value_counts().reset_index()
    risk_data.columns = ["Risk Level", "Students"]

    fig_risk = px.bar(
        risk_data,
        x="Risk Level",
        y="Students",
        text="Students",
        title="Students Across Academic Risk Categories"
    )

    st.plotly_chart(fig_risk, use_container_width=True)

    st.info(
        "What does this graph tell us? "
        "It compares the number of students classified as High, "
        "Medium, and Low academic risk."
    )


# =====================================================
# ACADEMIC SUPPORT RECOMMENDATIONS
# =====================================================

elif page == "Academic Recommendations":

    st.header("💡 Academic Support Recommendation System")

    st.write(
        "This system analyses student academic information "
        "and generates recommendations to help improve performance."
    )

    st.caption(
        "Recommendations are generated using transparent "
        "rule-based thresholds applied to the available dataset."
    )

    st.divider()

    st.subheader("Recommendation Overview")

    total_students = len(recommendation_df)

    high_priority = (
        recommendation_df["support_priority"] == "High"
    ).sum()

    medium_priority = (
        recommendation_df["support_priority"] == "Medium"
    ).sum()

    low_priority = (
        recommendation_df["support_priority"] == "Low"
    ).sum()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Students", total_students)
    col2.metric("High Priority", high_priority)
    col3.metric("Medium Priority", medium_priority)
    col4.metric("Low Priority", low_priority)

    st.divider()

    st.subheader("Student Support Priority Distribution")

    priority_data = (
        recommendation_df["support_priority"]
        .value_counts()
        .reset_index()
    )

    priority_data.columns = ["Priority", "Students"]

    fig_priority = px.pie(
        priority_data,
        names="Priority",
        values="Students",
        hole=0.45,
        title="Academic Support Priority"
    )

    st.plotly_chart(fig_priority, use_container_width=True)

    st.info(
        "What does this graph tell us? "
        "It shows how many students fall into High, Medium, "
        "and Low support priority groups. High priority indicates "
        "students who may need closer academic attention."
    )

    st.divider()

    st.subheader("Individual Student Recommendations")

    student_ids = sorted(
        recommendation_df["student_id"].astype(str).unique()
    )

    selected_id = st.selectbox(
        "Select Student ID",
        student_ids,
        key="recommendation_student"
    )

    student_result = recommendation_df[
        recommendation_df["student_id"].astype(str) == selected_id
    ].iloc[0]

    original_student = df[
        df["student_id"].astype(str) == selected_id
    ].iloc[0]

    st.write(f"### Student ID: {selected_id}")

    col1, col2, col3 = st.columns(3)

    col1.metric("GPA", f"{original_student['GPA']:.2f}")

    col2.metric(
        "Attendance",
        f"{original_student['attendance_rate'] * 100:.2f}%"
    )

    col3.metric(
        "Course Grade",
        f"{original_student['avg_course_grade']:.2f}%"
    )

    priority = student_result["support_priority"]

    if priority == "High":
        st.error("🔴 High Support Priority")

    elif priority == "Medium":
        st.warning("🟡 Medium Support Priority")

    else:
        st.success("🟢 Low Support Priority")

    st.write("### Recommended Actions")

    recommendations = generate_recommendations(original_student)

    for number, recommendation in enumerate(
        recommendations,
        start=1
    ):
        st.markdown(f"**{number}.** {recommendation}")

    st.divider()

    st.subheader("All Student Recommendations")

    priority_filter = st.multiselect(
        "Filter by Support Priority",
        options=["High", "Medium", "Low"],
        default=["High", "Medium", "Low"]
    )

    filtered_recommendations = recommendation_df[
        recommendation_df["support_priority"].isin(priority_filter)
    ]

    st.write(
        f"Students displayed: **{len(filtered_recommendations)}**"
    )

    st.dataframe(
        filtered_recommendations,
        use_container_width=True,
        hide_index=True
    )

    csv_recommendations = filtered_recommendations.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="📥 Download Academic Recommendation Report",
        data=csv_recommendations,
        file_name="academic_recommendations.csv",
        mime="text/csv"
    )

    st.info(
        "Note: The recommendation thresholds are initial project rules, "
        "not institution-approved academic standards. The system provides "
        "support suggestions and does not make decisions about students."
    )


# =====================================================
# STUDENT DIRECTORY
# =====================================================

elif page == "Student Directory":

    st.header("👨‍🎓 Student Directory")

    st.write(
        "Browse and search student records from the dataset."
    )

    search_id = st.text_input("Search by Student ID")

    majors = (
        ["All"]
        + sorted(df["major"].dropna().unique().tolist())
    )

    selected_major = st.selectbox("Filter by Major", majors)

    risks = (
        ["All"]
        + sorted(df["risk_level"].dropna().unique().tolist())
    )

    selected_risk = st.selectbox("Filter by Risk Level", risks)

    filtered_df = df.copy()

    if search_id:
        filtered_df = filtered_df[
            filtered_df["student_id"]
            .astype(str)
            .str.contains(search_id, case=False, na=False)
        ]

    if selected_major != "All":
        filtered_df = filtered_df[
            filtered_df["major"] == selected_major
        ]

    if selected_risk != "All":
        filtered_df = filtered_df[
            filtered_df["risk_level"] == selected_risk
        ]

    st.write(f"Students found: **{len(filtered_df)}**")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Student Records",
        data=csv_data,
        file_name="student_records.csv",
        mime="text/csv"
    )


# =====================================================
# STUDENT PROFILE
# =====================================================

elif page == "Student Profile":

    st.header("🔍 Individual Student Profile")

    student_ids = sorted(
        df["student_id"].astype(str).unique()
    )

    selected_id = st.selectbox("Select Student ID", student_ids)

    student = df[
        df["student_id"].astype(str) == selected_id
    ].iloc[0]

    st.subheader(f"Student ID: {selected_id}")

    col1, col2, col3 = st.columns(3)

    col1.metric("GPA", f"{student['GPA']:.2f}")

    col2.metric(
        "Course Grade",
        f"{student['avg_course_grade']:.2f}%"
    )

    col3.metric(
        "Attendance",
        f"{student['attendance_rate'] * 100:.2f}%"
    )

    st.divider()

    st.subheader("Student Information")

    profile = student.to_frame(name="Value")

    percentage_columns = [
        "attendance_rate",
        "assignment_submission_rate",
        "video_completion_rate"
    ]

    for column in percentage_columns:
        if column in profile.index:
            profile.loc[column, "Value"] = (
                f"{float(student[column]) * 100:.2f}%"
            )

    st.table(profile)

    st.divider()

    st.subheader("🤖 AI-Based Academic Risk Assessment")

    student_input = pd.DataFrame(
        [student[features].to_dict()]
    )

    prediction = risk_model.predict(student_input)[0]

    probabilities = risk_model.predict_proba(student_input)[0]

    classes = risk_model.named_steps[
        "classifier"
    ].classes_

    st.write("### Model-Estimated Risk Category")

    if prediction == "High":
        st.error("⚠️ High Academic Risk")

    elif prediction == "Medium":
        st.warning("⚡ Medium Academic Risk")

    else:
        st.success("✅ Low Academic Risk")

    st.write("### Risk Probability Distribution")

    probability_df = pd.DataFrame({
        "Risk Category": classes,
        "Probability": probabilities * 100
    })

    fig_probability = px.bar(
        probability_df,
        x="Risk Category",
        y="Probability",
        color="Risk Category",
        text_auto=".2f",
        title="Model-Estimated Risk Probabilities"
    )

    st.plotly_chart(fig_probability, use_container_width=True)

    st.info(
        "What does this graph tell us? "
        "It shows the model's estimated probability for each "
        "academic risk category for the selected student."
    )

    st.caption(
        "These probabilities represent the model's estimates "
        "of the dataset's existing risk labels. They are not "
        "validated predictions of future academic failure."
    )

    st.divider()

    st.subheader("📄 Download Student Report")

    pdf_file = generate_student_pdf(
        student,
        prediction
    )

    st.download_button(
        label="📥 Download Student Performance Report (PDF)",
        data=pdf_file,
        file_name=f"Student_Report_{selected_id}.pdf",
        mime="application/pdf"
    )


# =====================================================
# AT-RISK STUDENTS
# =====================================================

elif page == "At-Risk Students":

    st.header("⚠️ At-Risk Students")

    st.write(
        "Review students classified as having "
        "High or Medium academic risk."
    )

    risk_filter = st.multiselect(
        "Select Risk Levels",
        options=sorted(df["risk_level"].dropna().unique()),
        default=["High", "Medium"]
    )

    at_risk = df[
        df["risk_level"].isin(risk_filter)
    ].copy()

    st.metric(
        "Students in Selected Risk Categories",
        len(at_risk)
    )

    st.dataframe(
        at_risk.sort_values(
            by="GPA",
            ascending=True
        ),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Students Requiring Attention")

    low_attendance = at_risk[
        at_risk["attendance_rate"] < 0.75
    ]

    st.write(
        "Students with attendance below 75%: "
        f"**{len(low_attendance)}**"
    )

    st.dataframe(
        low_attendance[
            [
                "student_id",
                "major",
                "GPA",
                "attendance_rate",
                "risk_level"
            ]
        ],
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# AI RISK ANALYSIS
# =====================================================

elif page == "AI Risk Analysis":

    st.header("🤖 AI Risk Analysis")

    st.write(
        "Analyze the model's estimated risk categories "
        "for all students in the dataset."
    )

    with st.spinner("Analyzing student records..."):
        predictions = risk_model.predict(df[features])

    results = df[
        [
            "student_id",
            "major",
            "GPA",
            "attendance_rate"
        ]
    ].copy()

    results["Model Estimated Risk"] = predictions

    st.subheader("Model Risk Distribution")

    prediction_counts = (
        results["Model Estimated Risk"]
        .value_counts()
        .reset_index()
    )

    prediction_counts.columns = [
        "Risk Category",
        "Students"
    ]

    fig = px.pie(
        prediction_counts,
        names="Risk Category",
        values="Students",
        hole=0.45,
        title="Model-Estimated Risk Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.info(
        "What does this graph tell us? "
        "It displays the number of students assigned to each "
        "risk category by the machine learning model."
    )

    st.subheader("Student Risk Results")

    selected_risk = st.selectbox(
        "Filter Predicted Risk",
        ["All", "High", "Medium", "Low"]
    )

    if selected_risk != "All":
        results = results[
            results["Model Estimated Risk"] == selected_risk
        ]

    st.write(f"Records displayed: **{len(results)}**")

    st.dataframe(
        results,
        use_container_width=True,
        hide_index=True
    )

    csv_results = results.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download AI Risk Analysis",
        data=csv_results,
        file_name="ai_risk_analysis.csv",
        mime="text/csv"
    )

    st.info(
        "This model reproduces the dataset's existing risk labels. "
        "Its results should not be interpreted as validated predictions "
        "of future academic failure."
    )


# =====================================================
# SIDEBAR FOOTER
# =====================================================

st.sidebar.divider()

st.sidebar.caption("🎓 Student Performance Analyzer")

st.sidebar.caption("Dataset-Driven Academic Analytics")

st.sidebar.caption("Machine Learning: Random Forest")