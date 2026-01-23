# DevSecOps Demo Service

Минимальный FastAPI‑сервис, упакованный в Docker и сопровождаемый CI/CD и базовыми DevSecOps‑практиками: lint, тесты, SAST (Semgrep), скан образа (Trivy) и Dependabot.

## Быстрый старт

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install pytest
uvicorn app.main:app --reload
```

Проверка:

```bash
curl http://localhost:8000/health
```

## Тесты

```bash
pytest
```

## Docker

```bash
docker build -t devsecops-demo .
docker run -p 8000:8000 devsecops-demo
```

## CI/CD и безопасность

- `.github/workflows/ci.yml` — checkout → setup-python → flake8 → pytest.
- `.github/workflows/semgrep.yml` — SAST через Semgrep (config `p/ci`).
- `.github/workflows/security.yml` — сборка образа + Trivy image scan + загрузка SARIF.
- `.github/dependabot.yml` — еженедельные обновления зависимостей pip.

## Эндпоинты

- `GET /health` — liveness.
- `GET /vuln-demo?name=` — эхо‑эндпоинт для демонстраций SAST.
- `GET /` — приветствие сервиса.
