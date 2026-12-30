import calendar


# ==========================================
# 1. STUDENT DETAILS
# ==========================================

students = {

    "ID": list(range(1, 21)),

    "Name": [
        "Arun", "Priya", "Kumar", "Divya", "Rahul",
        "Sneha", "Ajay", "Kavya", "Vijay", "Nisha",
        "Karthik", "Meena", "Surya", "Anu", "Ravi",
        "Deepa", "Hari", "Swathi", "Manoj", "Keerthi"
    ],

    "Department": [
        "AI&DS", "CSE", "IT", "ECE", "AI&DS",
        "CSE", "IT", "AI&DS", "ECE", "CSE",
        "IT", "AI&DS", "CSE", "ECE", "IT",
        "AI&DS", "CSE", "IT", "ECE", "AI&DS"
    ],

    "Year": [
        2, 3, 2, 1, 3, 2, 1, 3, 2, 1,
        3, 2, 1, 3, 2, 1, 3, 2, 1, 3
    ],

    "Semester": [
        4, 6, 4, 2, 6, 4, 2, 6, 4, 2,
        6, 4, 2, 6, 4, 2, 6, 4, 2, 6
    ],

    "Section": [
        "A", "B", "A", "A", "B",
        "A", "B", "A", "B", "A",
        "B", "A", "B", "A", "B",
        "A", "B", "A", "B", "A"
    ],

    "Tamil": [
        85, 90, 75, 80, 88, 90, 85, 80, 95, 90,
        67, 78, 78, 67, 90, 45, 78, 90, 98, 76
    ],

    "English": [
        90, 85, 80, 95, 90, 67, 78, 78, 67, 90,
        45, 78, 90, 98, 76, 89, 67, 95, 78, 90
    ],

    "Maths": [
        95, 80, 85, 90, 88, 78, 78, 78, 67, 98,
        56, 87, 98, 98, 89, 46, 87, 98, 98, 89
    ],

    "Science": [
        80, 95, 90, 85, 92, 95, 80, 85, 90, 88,
        78, 78, 78, 67, 98, 56, 87, 98, 98, 89
    ],

    "Computer": [
        88, 92, 88, 90, 95, 95, 80, 85, 90, 88,
        46, 87, 98, 98, 89, 67, 78, 78, 67, 90
    ]
}


# ==========================================
# 2. TEACHER DETAILS
# ==========================================

teachers = [

    {"TeacherID": "T01", "TeacherName": "Ramesh", "Department": "AI&DS"},
    {"TeacherID": "T02", "TeacherName": "Priya", "Department": "CSE"},
    {"TeacherID": "T03", "TeacherName": "Kannan", "Department": "IT"},
    {"TeacherID": "T04", "TeacherName": "Meena", "Department": "ECE"},
    {"TeacherID": "T05", "TeacherName": "Suresh", "Department": "AI&DS"},
    {"TeacherID": "T06", "TeacherName": "Kavitha", "Department": "CSE"},
    {"TeacherID": "T07", "TeacherName": "Ravi", "Department": "IT"},
    {"TeacherID": "T08", "TeacherName": "Anitha", "Department": "ECE"}

]


# ==========================================
# 3. NON-TEACHING STAFF
# ==========================================

staff = [

    {"StaffID": "S01", "StaffName": "Mohan", "Role": "Office Assistant"},
    {"StaffID": "S02", "StaffName": "Lakshmi", "Role": "Accountant"},
    {"StaffID": "S03", "StaffName": "Bala", "Role": "Librarian"},
    {"StaffID": "S04", "StaffName": "Rani", "Role": "Lab Assistant"},
    {"StaffID": "S05", "StaffName": "Kumar", "Role": "Admin Assistant"}

]


# ==========================================
# 4. CLASS DETAILS
# ==========================================

class_combinations = sorted(
    set(
        zip(
            students["Department"],
            students["Year"],
            students["Section"]
        )
    )
)

classes = []

for number, (department, year, section) in enumerate(
    class_combinations, start=1
):

    classes.append({

        "ClassID": f"C{number:02d}",
        "Department": department,
        "Year": year,
        "Section": section

    })


# ==========================================
# 5. STUDENT ATTENDANCE
# ==========================================

attendance = []

for student_id in range(1, 21):

    for month in range(1, 13):

        total_days = calendar.monthrange(2026, month)[1]

        for day in range(1, total_days + 1):

            attendance.append({

                "StudentID": student_id,

                "Date": f"2026-{month:02d}-{day:02d}",

                "Status": (
                    "Absent"
                    if (student_id + day + month) % 7 == 0
                    else "Present"
                )

            })


# ==========================================
# 6. TEACHER ATTENDANCE
# ==========================================

teacher_attendance = []

for teacher_id in range(1, 9):

    for month in range(1, 13):

        total_days = calendar.monthrange(2026, month)[1]

        for day in range(1, total_days + 1):

            teacher_attendance.append({

                "TeacherID": f"T{teacher_id:02d}",

                "Date": f"2026-{month:02d}-{day:02d}",

                "Status": (
                    "Absent"
                    if (teacher_id + day + month) % 9 == 0
                    else "Present"
                )

            })


# ==========================================
# 7. ADMISSION DETAILS
# ==========================================

admissions = []

for student_id in range(1, 21):

    month = ((student_id - 1) % 12) + 1

    admissions.append({

        "StudentID": student_id,

        "AdmissionDate": f"2026-{month:02d}-10",

        "Status": "Active"

    })


# ==========================================
# 8. FEE DETAILS
# ==========================================

fees = []

for student_id in range(1, 21):

    fees.append({

        "StudentID": student_id,

        "FeeAmount": 50000,

        "PaidAmount": (
            50000 if student_id % 5 != 0 else 30000
        )

    })


# ==========================================
# 9. TEACHER PERFORMANCE
# ==========================================

teacher_performance = [

    {"TeacherID": "T01", "TeacherName": "Ramesh", "AverageMarks": 82},

    {"TeacherID": "T02", "TeacherName": "Priya", "AverageMarks": 88},

    {"TeacherID": "T03", "TeacherName": "Kannan", "AverageMarks": 75},

    {"TeacherID": "T04", "TeacherName": "Meena", "AverageMarks": 85},

    {"TeacherID": "T05", "TeacherName": "Suresh", "AverageMarks": 90},

    {"TeacherID": "T06", "TeacherName": "Kavitha", "AverageMarks": 78},

    {"TeacherID": "T07", "TeacherName": "Ravi", "AverageMarks": 80},

    {"TeacherID": "T08", "TeacherName": "Anitha", "AverageMarks": 86}

]


# ==========================================
# 10. MONTHLY ACADEMIC RESULTS
# ==========================================

monthly_results = []

months = [

    "January", "February", "March",
    "April", "May", "June",
    "July", "August", "September",
    "October", "November", "December"

]

for student_id in range(1, 21):

    for month_number, month in enumerate(months):

        monthly_results.append({

            "StudentID": student_id,

            "Month": month,

            "Total": 65 + (month_number * 2) + (student_id % 10)

        })