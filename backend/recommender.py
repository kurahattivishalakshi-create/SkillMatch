
def split_values(value):
    if value is None:
        return set()

    text = str(value).strip()

    if not text or text.lower() == "nan":
        return set()

    return {
        item.strip().lower()
        for item in text.split(";")
        if item.strip()
    }


def recommend_projects(skills, interests, level, projects_df):
    recommendations = []

    student_skills = split_values(";".join(skills))
    student_interests = split_values(";".join(interests))

    for _, project in projects_df.iterrows():

        required_skills = split_values(project["required_skills"])
        project_interests = split_values(project["interests"])

        matching_skills = student_skills & required_skills
        missing_skills = required_skills - student_skills
        matching_interests = student_interests & project_interests

        skill_score = (
            len(matching_skills) / len(required_skills) * 60
            if required_skills else 0
        )

        interest_score = (
            len(matching_interests) / len(project_interests) * 25
            if project_interests else 0
        )

        difficulty_score = (
            15 if level.lower() == str(project["difficulty"]).lower()
            else 0
        )

        final_score = skill_score + interest_score + difficulty_score

        if final_score > 0:
            recommendations.append({
                "project_id": int(project["project_id"]),
                "title": project["title"],
                "description": project["description"],
                "domain": project["domain"],
                "difficulty": project["difficulty"],
                "match_score": round(final_score, 2),
                "matched_skills": sorted(matching_skills),
                "missing_skills": sorted(missing_skills)
            })

    recommendations.sort(
        key=lambda x: x["match_score"],
        reverse=True
    )

    return recommendations
