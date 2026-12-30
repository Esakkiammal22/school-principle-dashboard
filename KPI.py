import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from data import (
    students,
    teachers,
    staff,
    classes,
    attendance,
    teacher_attendance,
    admissions,
    fees,
    teacher_performance,
    monthly_results
)


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="College Principal Dashboard",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 College Principal Dashboard")
st.caption("College Administration and Performance Monitoring System")


# ==========================================
# 2. CREATE DATAFRAMES
# ==========================================

df = pd.DataFrame(students)
teacher_df = pd.DataFrame(teachers)
staff_df = pd.DataFrame(staff)
class_df = pd.DataFrame(classes)

attendance_df = pd.DataFrame(attendance)
teacher_attendance_df = pd.DataFrame(teacher_attendance)

admission_df = pd.DataFrame(admissions)
fee_df = pd.DataFrame(fees)

teacher_performance_df = pd.DataFrame(teacher_performance)
monthly_df = pd.DataFrame(monthly_results)


# ==========================================
# 3. STUDENT RESULT CALCULATION
# ==========================================

subjects = [
    "Tamil",
    "English",
    "Maths",
    "Science",
    "Computer"
]

PASS_MARK = 50

df["Total"] = df[subjects].sum(axis=1)

df["Average"] = df["Total"] / len(subjects)

# A student must pass every subject.

df["Result"] = df[subjects].apply(
    lambda row: "PASS"
    if (row >= PASS_MARK).all()
    else "FAIL",
    axis=1
)

df["Class"] = (
    df["Department"].astype(str)
    + " - Year "
    + df["Year"].astype(str)
    + " - "
    + df["Section"].astype(str)
)


# ==========================================
# 4. GENERAL KPI CALCULATIONS
# ==========================================

total_students = len(df)
total_teachers = len(teacher_df)
total_staff = len(staff_df)
total_classes = len(class_df)

pass_count = (df["Result"] == "PASS").sum()
fail_count = (df["Result"] == "FAIL").sum()

pass_percentage = (
    pass_count / total_students * 100
    if total_students > 0 else 0
)

fail_percentage = (
    fail_count / total_students * 100
    if total_students > 0 else 0
)

average_marks = df["Average"].mean()


# ==========================================
# 5. CLASS ANALYSIS
# ==========================================

class_summary = df.groupby(
    ["Department", "Year", "Section"]
).size().reset_index(name="Student Count")

class_performance = df.groupby(
    "Class"
)["Average"].mean().sort_values(ascending=False)

department_performance = df.groupby(
    "Department"
)["Average"].mean().reset_index()

year_wise_count = df.groupby(
    "Year"
).size().reset_index(name="Student Count")

class_wise_count = df.groupby(
    "Class"
).size().reset_index(name="Student Count")


# ==========================================
# 6. STUDENT PERFORMANCE
# ==========================================

top_students = df.sort_values(
    "Average",
    ascending=False
).head(10)

low_students = df[df["Result"] == "FAIL"].sort_values(
    "Average"
)

subject_average = df[subjects].mean()


# ==========================================
# 7. STUDENT ATTENDANCE
# ==========================================

attendance_df["Date"] = pd.to_datetime(
    attendance_df["Date"]
)

attendance_df["Month"] = attendance_df["Date"].dt.month

total_attendance = len(attendance_df)

present_count = (
    attendance_df["Status"] == "Present"
).sum()

student_attendance_percentage = (
    present_count / total_attendance * 100
    if total_attendance > 0 else 0
)

monthly_attendance = attendance_df.groupby(
    "Month"
)["Status"].apply(
    lambda x: (x == "Present").mean() * 100
)

monthly_attendance = monthly_attendance.reindex(
    range(1, 13),
    fill_value=0
)

month_names = [
    "Jan", "Feb", "Mar", "Apr",
    "May", "Jun", "Jul", "Aug",
    "Sep", "Oct", "Nov", "Dec"
]

monthly_attendance.index = month_names


# ==========================================
# 8. TEACHER ATTENDANCE
# ==========================================

teacher_attendance_df["Date"] = pd.to_datetime(
    teacher_attendance_df["Date"]
)

teacher_attendance_df["Month"] = (
    teacher_attendance_df["Date"].dt.month
)

teacher_present = (
    teacher_attendance_df["Status"] == "Present"
).sum()

total_teacher_attendance = len(teacher_attendance_df)

teacher_attendance_percentage = (
    teacher_present / total_teacher_attendance * 100
    if total_teacher_attendance > 0 else 0
)

monthly_teacher_attendance = teacher_attendance_df.groupby(
    "Month"
)["Status"].apply(
    lambda x: (x == "Present").mean() * 100
)

monthly_teacher_attendance = (
    monthly_teacher_attendance.reindex(
        range(1, 13),
        fill_value=0
    )
)

monthly_teacher_attendance.index = month_names


# ==========================================
# 9. ADMISSION ANALYSIS
# ==========================================

admission_df["AdmissionDate"] = pd.to_datetime(
    admission_df["AdmissionDate"]
)

admission_df["Month"] = (
    admission_df["AdmissionDate"].dt.month
)

admission_growth = admission_df.groupby(
    "Month"
).size().reindex(
    range(1, 13),
    fill_value=0
)

admission_growth.index = month_names

dropout_count = (
    admission_df["Status"].astype(str).str.lower() == "dropout"
).sum()


# ==========================================
# 10. FEE ANALYSIS
# ==========================================

total_fee = fee_df["FeeAmount"].sum()

collected_fee = fee_df["PaidAmount"].sum()

pending_fee = total_fee - collected_fee

fee_percentage = (
    collected_fee / total_fee * 100
    if total_fee > 0 else 0
)


# ==========================================
# 11. TEACHER PERFORMANCE
# ==========================================

teacher_ranking = teacher_performance_df.sort_values(
    "AverageMarks",
    ascending=False
)


# ==========================================
# 12. MONTHLY ACADEMIC PROGRESS
# ==========================================

monthly_progress = monthly_df.groupby(
    "Month"
)["Total"].mean()

# Support both numeric months and month names.

if pd.api.types.is_numeric_dtype(monthly_progress.index):
    monthly_progress = monthly_progress.reindex(
        range(1, 13)
    )
    monthly_progress.index = month_names

else:
    monthly_order = [
        "January", "February", "March",
        "April", "May", "June",
        "July", "August", "September",
        "October", "November", "December"
    ]

    monthly_progress = monthly_progress.reindex(
        monthly_order
    ).dropna()


# ==========================================
# 13. OVERALL COLLEGE PERFORMANCE
# ==========================================

overall_performance = (
    pass_percentage
    + student_attendance_percentage
    + fee_percentage
) / 3


# ==========================================
# 14. SIDEBAR MENU
# ==========================================

st.sidebar.title("College Administration")

page = st.sidebar.radio(
    "Select Dashboard",
    [
        "Principal Overview",
        "Student Analysis",
        "Academic Performance",
        "Attendance Analysis",
        "Teacher Analysis",
        "Administration"
    ]
)


# ==========================================
# 15. PRINCIPAL OVERVIEW
# ==========================================

if page == "Principal Overview":

    st.header("Principal Overview")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Total Students", total_students)
    col2.metric("Total Teachers", total_teachers)
    col3.metric("Total Staff", total_staff)
    col4.metric("Total Classes", total_classes)
    col5.metric(
        "Attendance",
        f"{student_attendance_percentage:.2f}%"
    )

    st.subheader("Academic Summary")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Pass Percentage",
        f"{pass_percentage:.2f}%"
    )

    col2.metric(
        "Fail Percentage",
        f"{fail_percentage:.2f}%"
    )

    col3.metric(
        "Average Marks",
        f"{average_marks:.2f}"
    )

    st.subheader("College Overall Performance Score")

    st.progress(
        min(max(overall_performance / 100, 0), 1)
    )

    st.metric(
        "Overall Performance",
        f"{overall_performance:.2f}%"
    )

    st.caption(
        "Demo score calculated using pass percentage, "
        "student attendance and fee collection percentage."
    )


# ==========================================
# 16. STUDENT ANALYSIS
# ==========================================

elif page == "Student Analysis":

    st.header("Student Analysis")

    st.subheader("Year-wise Student Count")

    st.bar_chart(
        year_wise_count.set_index("Year")
    )

    st.subheader("Class-wise Student Count")

    st.bar_chart(
        class_wise_count.set_index("Class")
    )

    st.subheader("Class Performance Ranking")

    st.dataframe(
        class_performance.reset_index(),
        width="stretch",
        hide_index=True
    )

    st.subheader("Top 10 Students")

    st.dataframe(
        top_students[
            ["ID", "Name", "Department", "Average", "Result"]
        ],
        width="stretch",
        hide_index=True
    )

    st.subheader("Low Performing Students")

    st.dataframe(
        low_students[
            ["ID", "Name", "Department", "Average", "Result"]
        ],
        width="stretch",
        hide_index=True
    )

    st.subheader("Complete Student Details")

    st.dataframe(
        df,
        width="stretch",
        hide_index=True
    )


# ==========================================
# 17. ACADEMIC PERFORMANCE
# ==========================================

elif page == "Academic Performance":

    st.header("Academic Performance")

    col1, col2, col3 = st.columns(3)

    col1.metric("Pass Students", pass_count)
    col2.metric("Fail Students", fail_count)
    col3.metric("Average Marks", f"{average_marks:.2f}")

    st.subheader("Department-wise Performance")

    st.bar_chart(
        department_performance.set_index("Department")
    )

    st.dataframe(
        department_performance,
        width="stretch",
        hide_index=True
    )

    st.subheader("Subject-wise Average Marks")

    subject_table = subject_average.rename(
        "Average Marks"
    ).reset_index()

    subject_table.columns = [
        "Subject",
        "Average Marks"
    ]

    st.bar_chart(
        subject_table.set_index("Subject")
    )

    st.dataframe(
        subject_table,
        width="stretch",
        hide_index=True
    )

    st.subheader("Highest and Lowest Performing Class")

    highest_class = class_performance.idxmax()
    lowest_class = class_performance.idxmin()

    col1, col2 = st.columns(2)

    col1.success(
        f"Highest Performing Class: {highest_class}"
    )

    col2.warning(
        f"Lowest Performing Class: {lowest_class}"
    )

    st.subheader("Monthly Academic Progress")

    st.line_chart(monthly_progress)


# ==========================================
# 18. ATTENDANCE ANALYSIS
# ==========================================

elif page == "Attendance Analysis":

    st.header("Attendance Analysis")

    col1, col2 = st.columns(2)

    col1.metric(
        "Student Attendance",
        f"{student_attendance_percentage:.2f}%"
    )

    col2.metric(
        "Teacher Attendance",
        f"{teacher_attendance_percentage:.2f}%"
    )

    st.subheader("Monthly Student Attendance")

    st.line_chart(monthly_attendance)

    st.subheader("Monthly Teacher Attendance")

    st.line_chart(monthly_teacher_attendance)

    st.subheader("Student Attendance Records")

    st.dataframe(
        attendance_df,
        width="stretch",
        hide_index=True
    )

    st.subheader("Teacher Attendance Records")

    st.dataframe(
        teacher_attendance_df,
        width="stretch",
        hide_index=True
    )


# ==========================================
# 19. TEACHER ANALYSIS
# ==========================================

elif page == "Teacher Analysis":

    st.header("Teacher Analysis")

    st.metric(
        "Total Teachers",
        total_teachers
    )

    st.subheader("Teacher Performance")

    st.bar_chart(
        teacher_performance_df.set_index("TeacherName")[
            "AverageMarks"
        ]
    )

    st.subheader("Teacher Performance Ranking")

    st.dataframe(
        teacher_ranking,
        width="stretch",
        hide_index=True
    )

    st.subheader("Teacher Details")

    st.dataframe(
        teacher_df,
        width="stretch",
        hide_index=True
    )


# ==========================================
# 20. ADMINISTRATION
# ==========================================

elif page == "Administration":

    st.header("Administration")

    st.subheader("Staff Details")

    st.dataframe(
        staff_df,
        width="stretch",
        hide_index=True
    )

    st.subheader("Class Details")

    st.dataframe(
        class_df,
        width="stretch",
        hide_index=True
    )

    st.subheader("Admission Growth")

    st.bar_chart(admission_growth)

    st.metric(
        "Dropout Students",
        dropout_count
    )

    st.subheader("Fee Collection")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Fee",
        f"₹{total_fee:,.0f}"
    )

    col2.metric(
        "Collected Fee",
        f"₹{collected_fee:,.0f}"
    )

    col3.metric(
        "Pending Fee",
        f"₹{pending_fee:,.0f}"
    )

    st.progress(
        min(max(fee_percentage / 100, 0), 1)
    )

    st.write(
        f"Fee Collection Percentage: {fee_percentage:.2f}%"
    )

    st.subheader("Fee Details")

    st.dataframe(
        fee_df,
        width="stretch",
        hide_index=True
    )

    st.subheader("Admission Details")

    st.dataframe(
        admission_df,
        width="stretch",
        hide_index=True
    )


# ==========================================
# 21. FOOTER
# ==========================================

st.divider()

st.caption(
    "College Principal Dashboard | Sample Data | "
    "Python, Pandas, Streamlit and Matplotlib"
)