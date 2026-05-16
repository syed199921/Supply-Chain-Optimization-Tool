# Supply Chain Optimization Tool

A full-stack project scaffold for supply chain analytics, optimization, and dashboarding.

## Structure

- `backend/` - FastAPI endpoints and AI/data logic.
- `frontend/` - Streamlit dashboard prototype.
- `data/` - Raw input datasets.
- `docs/` - Project documentation and architecture notes.

## Quick start

1. Create a Python environment in the repository root.
2. Install backend dependencies:
   - `pip install -r backend/requirements.txt`
3. Install frontend dependencies:
   - `pip install -r frontend/requirements.txt`
4. Run backend:
   - `uvicorn backend.main:app --reload`
5. Run dashboard:
   - `streamlit run frontend/app.py`

## Git branching suggestion

Use separate branches to isolate work:

- `backend` for API and data processing features.
- `frontend` for dashboard and UI changes.
- `ai-model` for ML/optimization experiments.
