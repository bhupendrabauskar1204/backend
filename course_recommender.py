
def recommend_courses(missing_skills):

    courses = {}

    for skill in missing_skills:
        courses[skill] = f"https://www.google.com/search?q=learn+{skill}"

    return courses