# scran-it

Turns a photo, voice note or barcode into calories and macros.

## Run the API locally

Needs [uv](https://docs.astral.sh/uv/). In PowerShell:

```powershell
cd apps/api
uv run uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/health, or http://127.0.0.1:8000/docs for the generated API docs.

## Check the API

```powershell
cd apps/api
uv run pytest
uv run ruff check
uv run ruff format --check
uv run mypy app tests
```
