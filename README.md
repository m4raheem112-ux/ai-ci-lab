# Lab 07 — AI-Enabled CI Pipeline

## Windows PowerShell setup
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Part 1 verification
```powershell
flake8 app tests --max-line-length 100
python -m pytest tests -v
python -m pytest tests -m core -v
```
The original order tests have two core tests. The included graded inventory extension adds three more core tests.

## Part 2
```powershell
python ml/generate_history.py
python ml/train.py
python ml/predict_risk.py origin/main
python ml/flaky.py
```
Prediction requires a git repository and an `origin/main` base ref.

## Part 3
```powershell
python -m perf.measure perf/baseline.json
python -m perf.measure perf/current.json
python perf/perf_gate.py
```
Temporarily add `_ = sum(i * i for i in range(200))` inside the parse loop to demonstrate a slowdown, remeasure, run the gate, then remove the line. Threshold variables: P95_LIMIT_PCT, P99_LIMIT_PCT, MEMORY_LIMIT_PCT.

## Part 4
```powershell
git init -b main
git add .
git commit -m "Initial pipeline"
gh repo create ai-ci-lab --public --source=. --push
```
Then create the small and large PR branches from the lab handout and configure branch protection after checks appear.

## Part 5
```powershell
docker build -f Dockerfile.jenkins -t jenkins-python .
docker run -d --name jenkins -p 8080:8080 -v jenkins_home:/var/jenkins_home jenkins-python
docker exec jenkins cat /var/jenkins_home/secrets/initialAdminPassword
```
Open http://localhost:8080 and create a Multibranch Pipeline connected to the GitHub repository.

Synthetic data is for this teaching exercise. Report actual local, GitHub and Jenkins results; do not claim unverified checks passed.

Testing AI-enabled CI pipeline through pull request.
