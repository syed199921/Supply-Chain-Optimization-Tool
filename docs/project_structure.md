# Project Structure

This repository is organized as a full-stack supply chain optimization tool.

- `backend/` - API server, data processing, and AI model logic.
- `frontend/` - Dashboard and visualization interface.
- `data/` - Raw dataset storage.
- `docs/` - Architecture notes, reports, and specifications.

## Recommended branches

- `backend` - Backend API and model development
- `frontend` - Dashboard and UI work
- `ai-model` - Model experiments, training scripts, and evaluation

## Startup commands

- Backend: `uvicorn backend.main:app --reload`
- Frontend: `streamlit run frontend/app.py`
