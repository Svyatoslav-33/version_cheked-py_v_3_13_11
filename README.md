# Python Version Checker — FastAPI and Vue Starter

A Python 3.13.11 learning repository with a small FastAPI backend and a Vue 3 + TypeScript frontend scaffold. It is an early project: the API currently exposes a welcome route and a health check, while the frontend is still the default Vue starter screen.

**Keywords:** Python 3.13.11, FastAPI starter, Vue 3, TypeScript, Vite, Python web development practice.

## What works today

- `GET /` returns a short API welcome message.
- `GET /health` reports that the backend is running.
- The frontend can be installed and built independently with npm.

User management, a Telegram bot, authentication, an admin dashboard, and database migrations are not implemented yet. Docker files and several backend modules are placeholders; the repository does not currently provide a complete deployment.

## Backend

Use Python 3.13.11 or a compatible newer Python:

```bash
git clone https://github.com/Svyatoslav-33/version_cheked-py_v_3_13_11.git
cd version_cheked-py_v_3_13_11
python -m venv .venv
```

Activate the virtual environment (`source .venv/bin/activate` on Linux/macOS, or `.venv\Scripts\Activate.ps1` in PowerShell), then install and run:

```bash
python -m pip install -r requirements.txt
uvicorn backend.main:app --reload
```

The API is available at <http://127.0.0.1:8000>; interactive documentation is at <http://127.0.0.1:8000/docs>.

## Frontend

```bash
cd frontend
npm install
npm run dev
```

The Vue app is a starter scaffold and is not connected to the backend yet. Use `npm run build` for a production build.

## Русский

Учебный проект под Python 3.13.11: небольшой backend на FastAPI и заготовка frontend на Vue 3, TypeScript и Vite. Сейчас backend предоставляет только `/` и `/health`; интерфейс Vue пока остаётся стартовым шаблоном. Пользователи, бот, авторизация, админ-панель и полноценный Docker-запуск ещё не реализованы.
