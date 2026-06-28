from models.student import Student
from warehouse.models_dw import FactStudentPerformance


# =========================
# ADMIN STATS
# =========================
def get_admin_stats():

    students = Student.query.all() or []

    total_students = len(students)

    if total_students == 0:
        return {
            "total": 0,
            "avg_score": 0,
            "max_score": 0,
            "min_score": 0
        }

    scores = [float(s.previous_gpa or 0) for s in students]

    return {
        "total": total_students,
        "avg_score": sum(scores) / total_students,
        "max_score": max(scores),
        "min_score": min(scores)
    }


# =========================
# KPI METRICS
# =========================
def get_kpis():

    facts = FactStudentPerformance.query.all() or []

    scores = [float(f.performance_score or 0) for f in facts]

    if not scores:
        return {
            "total_students": len(facts),
            "avg_performance": 0,
            "max_performance": 0,
            "min_performance": 0
        }

    return {
        "total_students": len(facts),
        "avg_performance": sum(scores) / len(scores),
        "max_performance": max(scores),
        "min_performance": min(scores)
    }


# =========================
# STUDY HOURS DISTRIBUTION
# =========================
def study_hours_distribution():

    facts = FactStudentPerformance.query.all() or []

    hours = [float(f.study_hours or 0) for f in facts]

    return {
        "0-2": len([h for h in hours if h <= 2]),
        "3-5": len([h for h in hours if 3 <= h <= 5]),
        "6-8": len([h for h in hours if 6 <= h <= 8]),
        "9+": len([h for h in hours if h >= 9]),
    }


# =========================
# RISK PREDICTION
# =========================
def predict_risk_students():

    students = Student.query.all() or []

    risk_students = []

    for s in students:

        gpa = float(s.previous_gpa or 0)
        attendance = float(s.attendance or 0)
        study = float(s.study_hours or 0)

        risk_score = (
            (100 - gpa) * 0.5 +
            (100 - attendance) * 0.3 +
            (10 - study) * 2
        )

        if risk_score > 80:
            risk_students.append({
                "id": s.id,
                "name": s.user.full_name if s.user else "Unknown",
                "risk_score": round(risk_score, 2)
            })

    return sorted(risk_students, key=lambda x: x["risk_score"], reverse=True)


# =========================
# TREND ANALYSIS
# =========================
def performance_trend_analysis():

    students = Student.query.all() or []

    high = len([s for s in students if (s.previous_gpa or 0) >= 80])
    medium = len([s for s in students if 50 <= (s.previous_gpa or 0) < 80])
    low = len([s for s in students if (s.previous_gpa or 0) < 50])

    total = len(students) or 1

    return {
        "high_ratio": round(high / total * 100, 2),
        "medium_ratio": round(medium / total * 100, 2),
        "low_ratio": round(low / total * 100, 2),
    }


# =========================
# RECOMMENDATIONS
# =========================
def admin_recommendations():

    students = Student.query.all() or []

    recommendations = []

    for s in students:

        gpa = float(s.previous_gpa or 0)
        attendance = float(s.attendance or 0)

        if gpa < 60:
            recommendations.append(f"Student {s.id}: Needs academic support")

        if attendance < 50:
            recommendations.append(f"Student {s.id}: High absenteeism alert")

        if gpa >= 85:
            recommendations.append(f"Student {s.id}: Excellence candidate")

    return recommendations[:10]