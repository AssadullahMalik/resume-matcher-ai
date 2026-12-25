
import sys
from pathlib import Path

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from matcher.data_gen import generate_dataset, save_jsonl


def test_dataset_counts():
    candidates, jobs, applications = generate_dataset(seed=42)

    assert len(candidates) == 300
    assert len(jobs) == 60
    assert len(applications) == 1200


def test_reproducibility(tmp_path):
    first_run = generate_dataset(seed=42)
    second_run = generate_dataset(seed=42)

    filenames = [
        "candidates.jsonl",
        "jobs.jsonl",
        "applications.jsonl"
    ]

    first_dir = tmp_path / "first"
    second_dir = tmp_path / "second"

    for records, filename in zip(first_run, filenames):
        save_jsonl(records, filename, first_dir)

    for records, filename in zip(second_run, filenames):
        save_jsonl(records, filename, second_dir)

    for filename in filenames:
        first_file = (first_dir / filename).read_bytes()
        second_file = (second_dir / filename).read_bytes()

        assert first_file == second_file
