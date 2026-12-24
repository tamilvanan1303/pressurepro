# PressurePro AI
A performance-training tool. It is not a medical or psychological diagnostic system.

## Status
**Implemented (Phase 1):** project structure, domain registry, `/api/health`, `/api/domains`,
React page listing domains.
**Not yet implemented:** database, login, assessment, simulations, scoring, ML, adaptive engine,
chatbot, camera, microphone, dashboard, reports, deployment.

## Run (Python 3.10+, Node 20+)
Backend:

    cd backend
    python -m venv .venv
    source .venv/bin/activate      # Windows: .venv\Scripts\activate
    pip install -r requirements.txt
    uvicorn app.main:app --reload

API docs: http://localhost:8000/docs

Frontend, in a second terminal:

    cd frontend
    npm install
    npm run dev

Open http://localhost:5173. You should see five domains.

Tests (no packages needed):

    cd backend
    python -m unittest discover -s tests -v

## Files
- `backend/app/main.py`: app entry point and CORS
- `backend/app/api/routes.py`: REST endpoints
- `backend/app/core/config.py`: settings
- `backend/app/domains/`: domain definitions and scoring weights
- `frontend/src/`: React app
- `docs/architecture.md`: system design
"# pressurepro" 
