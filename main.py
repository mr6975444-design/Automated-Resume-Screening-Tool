
from pathlib import Path
import pandas as pd

from src.extractor import extract_text
from src.cleaner import clean_text
from src.matcher import calculate_similarity, find_matching_skills
from src.ranker import calculate_final_score, rank_candidates


RESUME_FOLDER = Path("resumes")
JOB_FILE = Path("data/job_description.txt")
SKILLS_FILE = Path("data/required_skills.txt")
OUTPUT_FOLDER = Path("outputs")


def main():

    OUTPUT_FOLDER.mkdir(exist_ok=True)

    job_text = clean_text(extract_text(JOB_FILE))

    with open(SKILLS_FILE, "r", encoding="utf-8") as file:
        required_skills = [
            line.strip().lower()
            for line in file
            if line.strip()
        ]

    candidates = []

    for resume_file in RESUME_FOLDER.iterdir():

        if resume_file.suffix.lower() not in [".txt", ".pdf", ".docx"]:
            continue

        try:
            raw_text = extract_text(resume_file)
            resume_text = clean_text(raw_text)

            similarity = calculate_similarity(
                resume_text,
                job_text
            )

            matching, missing = find_matching_skills(
                resume_text,
                required_skills
            )

            final_score, coverage = calculate_final_score(
                similarity,
                matching,
                required_skills
            )

            candidates.append({
                "candidate": resume_file.stem,
                "similarity": similarity,
                "skill_coverage": coverage,
                "final_score": final_score,
                "matching_skills": ", ".join(matching),
                "missing_skills": ", ".join(missing)
            })

        except Exception as error:
            print(f"Could not process {resume_file.name}: {error}")

    ranked_candidates = rank_candidates(candidates)

    for index, candidate in enumerate(ranked_candidates, start=1):
        candidate["rank"] = index

    df = pd.DataFrame(ranked_candidates)

    columns = [
        "rank",
        "candidate",
        "similarity",
        "skill_coverage",
        "final_score",
        "matching_skills",
        "missing_skills"
    ]

    df = df[columns]

    output_file = OUTPUT_FOLDER / "candidate_ranking.csv"

    df.to_csv(output_file, index=False)

    print("\nCANDIDATE RANKING REPORT")
    print("=======================")

    if df.empty:
        print("No supported resumes were found.")
    else:
        print(df.to_string(index=False))

    print(f"\nCSV report saved to: {output_file}")


if __name__ == "__main__":
    main()
