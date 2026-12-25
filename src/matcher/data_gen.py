
import json
import random
from datetime import datetime, timedelta
from pathlib import Path


SEED = 42

START_DATE = datetime(2026, 6, 25)
END_DATE = datetime(2026, 12, 25)

CITIES = [
    "Karachi",
    "Lahore",
    "Islamabad",
    "Hyderabad",
    "Peshawar",
    "Quetta",
    "Multan",
    "Faisalabad",
]

SKILLS = [
    "Python",
    "python ",
    "Java",
    "JavaScript",
    "React",
    "Node.js",
    "NodeJS",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "scikit-learn",
    "FastAPI",
    "Docker",
    "AWS",
    "Git",
    "HTML",
    "CSS",
    "TypeScript",
    "MongoDB",
]

JOB_TITLES = [
    "Python Developer",
    "Frontend Developer",
    "Backend Developer",
    "Full Stack Developer",
    "Machine Learning Engineer",
    "Data Analyst",
    "Data Scientist",
    "AI Engineer",
    "Software Engineer",
    "DevOps Engineer",
]

def random_date(rng, start, end):
    total_seconds = int((end - start).total_seconds())
    return start + timedelta(seconds=rng.randint(0, total_seconds))


def generate_candidates(rng):
    candidates = []

    for i in range(1, 301):
        fresh_grad = rng.random() < 0.25

        if fresh_grad:
            years_exp = 0
            raw_skills = rng.sample(SKILLS, rng.randint(1, 3))
        else:
            years_exp = rng.randint(1, 12)
            raw_skills = rng.sample(SKILLS, rng.randint(3, 8))

        candidates.append({
            "candidate_id": f"C{i:04d}",
            "city": rng.choice(CITIES),
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": (
                f"Candidate has {years_exp} years of experience. "
                f"Skills include {', '.join(raw_skills)}. "
                f"Interested in software and technology roles."
            )
        })

    return candidates


def generate_jobs(rng):
    jobs = []

    for i in range(1, 61):
        required_count = rng.randint(2, 4)
        required_skills = rng.sample(SKILLS, required_count)

        remaining_skills = [
            skill for skill in SKILLS
            if skill not in required_skills
        ]

        preferred_skills = rng.sample(
            remaining_skills,
            rng.randint(1, 3)
        )

        jobs.append({
            "job_id": f"J{i:03d}",
            "title": rng.choice(JOB_TITLES),
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "created_at": random_date(
                rng, START_DATE, END_DATE
            ).isoformat()
        })

    return jobs


def generate_applications(rng, candidates, jobs):
    applications = []

    candidate_ids = [
        candidate["candidate_id"] for candidate in candidates
    ]

    job_lookup = {
        job["job_id"]: job for job in jobs
    }

    all_pairs = [
        (candidate_id, job["job_id"])
        for candidate_id in candidate_ids
        for job in jobs
    ]

    selected_pairs = rng.sample(all_pairs, 1200)

    for candidate_id, job_id in selected_pairs:
        job = job_lookup[job_id]

        created_at = datetime.fromisoformat(job["created_at"])

        applied_at = random_date(
            rng, created_at, END_DATE
        )

        applications.append({
            "candidate_id": candidate_id,
            "job_id": job_id,
            "applied_at": applied_at.isoformat(),
            "shortlisted": rng.choices(
                [0, 1],
                weights=[75, 25]
            )[0]
        })

    return applications


def save_jsonl(records, filename, output_dir=None):
    if output_dir is None:
        output_dir = (
            Path(__file__).resolve().parents[2]
            / "data"
            / "synthetic"
        )

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / filename

    with output_path.open("w", encoding="utf-8", newline="\n") as file:
        for record in records:
            file.write(
                json.dumps(
                    record,
                    sort_keys=True,
                    ensure_ascii=False
                ) + "\n"
            )
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / filename

    with output_path.open("w", encoding="utf-8", newline="\n") as file:
        for record in records:
            file.write(
                json.dumps(
                    record,
                    sort_keys=True,
                    ensure_ascii=False
                ) + "\n"
            )


def generate_dataset(seed=SEED):
    rng = random.Random(seed)

    candidates = generate_candidates(rng)
    jobs = generate_jobs(rng)
    applications = generate_applications(
        rng, candidates, jobs
    )

    return candidates, jobs, applications


def main():
    candidates, jobs, applications = generate_dataset()

    save_jsonl(candidates, "candidates.jsonl")
    save_jsonl(jobs, "jobs.jsonl")
    save_jsonl(applications, "applications.jsonl")

    print(f"Candidates generated: {len(candidates)}")
    print(f"Jobs generated: {len(jobs)}")
    print(f"Applications generated: {len(applications)}")
    print("Dataset generation completed successfully.")


if __name__ == "__main__":
    main()
