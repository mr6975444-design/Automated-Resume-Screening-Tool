
def calculate_final_score(similarity, matching_skills, required_skills):
    """
    Calculate a prototype matching score using:
    55% TF-IDF similarity
    45% required skill coverage
    """

    if not required_skills:
        skill_coverage = 0
    else:
        skill_coverage = (
            len(matching_skills) / len(required_skills)
        ) * 100

    final_score = (
        0.55 * similarity
        + 0.45 * skill_coverage
    )

    return round(final_score, 2), round(skill_coverage, 2)


def rank_candidates(candidates):
    """
    Rank candidates by their prototype matching scores.
    """

    return sorted(
        candidates,
        key=lambda candidate: candidate["final_score"],
        reverse=True
    )
