# Backend Deployment

This folder contains the Flask backend for the Placement Portal.

## Recommended deployment hosts

- Render
- Railway
- Fly.io
- Any Python host with Gunicorn support

## Setup

1. Copy `.env.example` to `.env`.
2. Set environment variables:
   - `SQLALCHEMY_DATABASE_URI`
   - `JWT_SECRET_KEY`
   - `GENAI_API_KEY`
   - `UPLOAD_FOLDER`
   - `PORT`
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   gunicorn app:app --bind 0.0.0.0:$PORT --timeout 60
   ```

## Render deployment

This folder is ready for Render deployment using the root `render.yaml` manifest.

After connecting the repo to Render, the backend service should be configured with:

- `SQLALCHEMY_DATABASE_URI` from the managed database
- `JWT_SECRET_KEY`
- `GENAI_API_KEY`
- `UPLOAD_FOLDER` (optional; defaults to `uploads/resumes`)
- `PORT=5000`

The frontend static site should be configured with:

- `VITE_API_BASE_URL=https://<your-backend-host>`

## Vercel frontend integration

After deploying the backend, set this variable in your Vercel frontend project:

- `VITE_API_BASE_URL=https://<your-backend-host>`

## Notes

- For production, do not use the default SQLite path if you need shared persistence across deployments.
- If you choose a managed database such as PostgreSQL, update `SQLALCHEMY_DATABASE_URI` accordingly.
