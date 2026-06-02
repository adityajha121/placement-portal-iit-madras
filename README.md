# Placement Portal

This repository contains:

- `frontend/` — Vue 3 + Vite frontend app
- `backend/` — Flask backend API with SQLite and Google Generative AI support

## Vercel-friendly deployment

### Frontend

Deploy the `frontend/` folder as a Vercel project:

- Build command: `npm run build`
- Output directory: `dist`
- Set environment variable: `VITE_API_BASE_URL=https://<your-backend-host>`

The frontend already uses `frontend/src/api.js` to read `VITE_API_BASE_URL` dynamically.

### Backend

The Flask backend is best hosted on a separate Python host such as Render, Railway, or Fly.

Use the files in `backend/`:

- `backend/requirements.txt`
- `backend/Procfile`
- `backend/runtime.txt`
- `backend/.env.example`

Set the backend host URL in Vercel as `VITE_API_BASE_URL`.

## Render deployment

This repository also includes `render.yaml` for a Render full-stack deployment:

- `placement-portal-backend` — Python web service in `backend/`
- `placement-portal-frontend` — static site in `frontend/`
- `placement-portal-db` — managed PostgreSQL database

After pushing the repo to GitHub, connect it to Render and deploy from `render.yaml`.

### Why this setup

Vercel is ideal for the static Vue frontend. The current Flask backend uses SQLite and local file uploads, which are not suitable for Vercel serverless functions without an external database and storage.

If you want true Vercel-only hosting later, the backend must be rewritten as serverless functions and use an external managed database.
