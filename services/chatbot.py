from models.student import Student


def ai_chatbot_response(message, user_id=None):

    message = message.lower()

    student = None

    if user_id:
        student = Student.query.filter_by(user_id=user_id).first()

    students = Student.query.all() or []

    if "how many students" in message:
        return f"There are {len(students)} students in the system."

    if "top student" in message:
        if not students:
            return "No students available."

        top = max(students, key=lambda s: s.previous_gpa or 0)
        return f"🏆 Top student is ID {top.id} with GPA {top.previous_gpa}"

    if "average" in message:
        if not students:
            return "No data available."

        avg = sum([s.previous_gpa or 0 for s in students]) / len(students)
        return f"📊 Average GPA is {round(avg, 2)}"

    if student:

        gpa = student.previous_gpa or 0
        attendance = student.attendance or 0
        study = student.study_hours or 0

        if "my performance" in message:
            return f"Your GPA: {gpa}, Study Hours: {study}, Attendance: {attendance}%"

        if "risk" in message:
            risk_score = (
                (100 - gpa) * 0.4 +
                (100 - attendance) * 0.4 +
                (10 - study) * 2
            )

            if risk_score > 80:
                return "🔴 High Risk"
            elif risk_score > 50:
                return "🟡 Medium Risk"
            return "🟢 Low Risk"

    return "I can help you with stats, performance, risk, and advice."