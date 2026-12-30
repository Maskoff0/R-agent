# gh-homepage

A minimal Python homepage service resembling GitHub's homepage.

## Setup

```bash
pip install -r app/requirements.txt
pip install pytest httpx
```

## Run

```bash
uvicorn app.main:app --reload
```

## Test

```bash
pytest
```

## CI

GitHub Actions runs `pytest` on every push and pull request.
