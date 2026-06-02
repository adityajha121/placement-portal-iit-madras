# Deployment Guide

## Step 1: Push to GitHub

1. Go to https://github.com/new and create a new repository named `placement-portal`
2. In your terminal, run:
   ```bash
   cd c:\Users\aadit\Desktop\Placement_portal@IIT_MADRAS
   git remote add origin https://github.com/YOUR_USERNAME/placement-portal.git
   git branch -M main
   git push -u origin main
   ```
   (Replace `YOUR_USERNAME` with your GitHub username)

## Step 2: Deploy Backend to Render

1. Go to https://render.com and sign up (free)
2. Click "New +" → "Web Service"
3. Select "Deploy existing repository" and search for your `placement-portal` repo
4. Fill in:
   - **Name**: `placement-portal-api` (or any name)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app --bind 0.0.0.0:$PORT --timeout 60`
   - **Root Directory**: `backend`
5. Click "Create Web Service"
6. Under "Environment" tab, add these variables:
   - `SQLALCHEMY_DATABASE_URI` = `sqlite:///ppa.db`
   - `JWT_SECRET_KEY` = `your-secret-key-here`
   - `GENAI_API_KEY` = `your-google-genai-api-key`
   - `PORT` = `5000`
7. Wait for deployment (2-3 minutes)
8. Copy the Render URL (e.g., `https://placement-portal-api.onrender.com`)

## Step 3: Connect Frontend to Backend

1. Go to your Vercel project: https://vercel.com
2. Go to **Settings** → **Environment Variables**
3. Add: 
   - **Name**: `VITE_API_BASE_URL`
   - **Value**: `https://placement-portal-api.onrender.com` (your Render URL from Step 2)
4. Click **Deploy** to redeploy with the new environment variable
5. Done! Your app is now fully deployed 🚀

---

**Frontend URL**: https://frontend-zeta-eosin-52.vercel.app
**Backend URL**: Will be provided after Render deployment
