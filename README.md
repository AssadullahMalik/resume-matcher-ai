# Resume Matcher AI

A CPU-only resume matching system that generates synthetic candidate profiles, job descriptions, and application outcomes for developing and testing an intelligent recruitment matching pipeline.

## Week 1 – Repository Bootstrap

### Current Features

- Generates 300 synthetic candidate profiles.
- Generates 60 synthetic job descriptions.
- Generates 1,200 application records.
- Includes realistic skill variations, mixed casing, and aliases.
- Uses a fixed random seed for reproducible datasets.
- Saves generated data in JSONL format.
- Includes automated tests using pytest.

### Project Structure

```text
resume-matcher-ai/
├── data/
│   └── synthetic/
├── src/
│   └── matcher/
│       ├── __init__.py
│       ├── data_gen.py
│       ├── taxonomy/
│       ├── ranking/
│       ├── safety/
│       └── api/
├── tests/
│   └── test_data_gen.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```

### Installation

```bash
git clone https://github.com/AssadullahMalik/resume-matcher-ai.git
cd resume-matcher-ai

python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### Generate Synthetic Data

```bash
python src/matcher/data_gen.py
```

Generated files:

- `data/synthetic/candidates.jsonl`
- `data/synthetic/jobs.jsonl`
- `data/synthetic/applications.jsonl`

### Run Tests

```bash
python -m pytest tests/ -v
```

### Dataset Statistics

| Dataset | Records |
|---|---:|
| Candidates | 300 |
| Jobs | 60 |
| Applications | 1,200 |

### Development Approach

The project is designed to run locally on a CPU without requiring paid API keys. Development will progress through data generation, skill taxonomy, ranking, safety, and API modules.