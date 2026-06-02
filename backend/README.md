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
   gunicorn app:app
   ```

## Vercel frontend integration

After deploying the backend, set this variable in your Vercel frontend project:

- `VITE_API_BASE_URL=https://<your-backend-host>`

## Notes

- For production, do not use the default SQLite path if you need shared persistence across deployments.
- If you choose a managed database such as PostgreSQL, update `SQLALCHEMY_DATABASE_URI` accordingly.
