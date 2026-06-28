from models.student import Student
from openai import OpenAI
import os

# =========================
# SAFE INIT (important fix)
# =========================

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


# =========================
# GET STUDENT CONTEXT
# =========================
def get_student_context(user_id):

    student = Student.query.filter_by(user_id=user_id).first()

    if not student:
        return None

    return f"""
Student Profile:
- GPA: {student.previous_gpa}
- Attendance: {student.attendance}
- Study Hours: {student.study_hours}
- Assignment Completion: {student.assignment_completion}
- Sleep Hours: {student.sleep_hours}
- Social Media Hours: {student.social_media_hours}
- Exercise Hours: {student.exercise_hours}
- Discipline: {student.discipline}
"""


# =========================
# CHATBOT (REAL GPT)
# =========================
def ai_chatbot_response(message, user_id=None):

    # ❗ لو API KEY مش موجود
    if client is None:
        return "⚠️ OpenAI API key is not configured. Please set OPENAI_API_KEY."

    student_context = get_student_context(user_id)

    system_prompt = """
You are an expert AI academic advisor.
You analyze student performance data and give personalized, practical advice.
Be concise, friendly, and motivating.
Focus on improving study habits, attendance, and performance.
"""

    user_prompt = f"""
User message:
{message}

Student data:
{student_context if student_context else "No student data available"}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.7
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        return f"AI Error: {str(e)}"