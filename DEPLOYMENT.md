# Deployment Guide - AI Trip Planning Agent

## Deploy to Streamlit Cloud (FREE)

### Step 1: Push to GitHub

1. Create a new repository on GitHub (https://github.com/new)
2. Initialize git and push your code:

```bash
git init
git add .
git commit -m "Initial commit - AI Trip Planning Agent"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git push -u origin main
```

### Step 2: Deploy on Streamlit Cloud

1. Go to https://share.streamlit.io/
2. Sign in with your GitHub account
3. Click "New app"
4. Select your repository
5. Set main file path: `app.py`
6. Click "Advanced settings"
7. Add your secrets (API keys):

```toml
GOOGLE_API_KEY = "AIzaSyBQNQT07htA0CN7gMp_xfiMTQuZUqA1yeE"
OPENWEATHER_API_KEY = "bc2007fda77eb2443418c48c688c1460"
GROQ_API_KEY = "your_groq_api_key_if_you_have_one"
```

8. Click "Deploy"
9. Wait 2-3 minutes for deployment
10. Your app will be live at: `https://YOUR_USERNAME-YOUR_REPO_NAME.streamlit.app`

### Step 3: Share the Link

Once deployed, you'll get a public URL like:
`https://your-trip-planner.streamlit.app`

Share this link for your assignment!

---

## Alternative: Deploy to Hugging Face Spaces (FREE)

1. Create account at https://huggingface.co/
2. Create new Space (Streamlit)
3. Upload all files
4. Add secrets in Settings > Variables and secrets
5. Your app will be at: `https://huggingface.co/spaces/YOUR_USERNAME/YOUR_SPACE_NAME`

---

## Alternative: Deploy to Render (FREE)

1. Create account at https://render.com/
2. Create new Web Service
3. Connect your GitHub repo
4. Build command: `pip install -r requirements.txt`
5. Start command: `streamlit run app.py --server.port=$PORT --server.address=0.0.0.0`
6. Add environment variables (API keys)
7. Deploy!

---

## Quick Deploy with Streamlit Cloud (Recommended)

**Fastest option - No GitHub needed:**

1. Install Streamlit CLI: `pip install streamlit`
2. Run: `streamlit run app.py`
3. Click "Deploy" button in top-right corner
4. Follow the prompts
5. Get your public URL instantly!

---

## Important Notes

- **Never commit `.env` file** - it's in `.gitignore`
- **Add API keys as secrets** in deployment platform
- **Free tier limits**: Streamlit Cloud allows 1 app, unlimited viewers
- **App will sleep** after inactivity on free tier (wakes up when accessed)
