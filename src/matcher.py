
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_similarity(resume_text, job_description):
    """
    Calculate similarity between a resume and job description
    using TF-IDF and cosine similarity.
    """

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    return round(float(similarity) * 100, 2)


def find_matching_skills(resume_text, required_skills):
    """
    Identify matching and missing required skills.
    """

    matching_skills = []
    missing_skills = []

    for skill in required_skills:
        skill = skill.strip().lower()

        if skill and skill in resume_text.lower():
            matching_skills.append(skill)
        elif skill:
            missing_skills.append(skill)

    return matching_skills, missing_skills
