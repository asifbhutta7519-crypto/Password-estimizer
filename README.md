# Password Crack Time - Flask + Frontend
Project that runs your original Python password cracking-time calculation as a Flask backend,
with a simple frontend (HTML + JS) that calls the API.

## Local run
1. Create virtual env: `python -m venv venv`
2. Activate: `source venv/bin/activate` (Linux/Mac) or `venv\Scripts\activate` (Windows)
3. Install: `pip install -r requirements.txt`
4. Run: `gunicorn --bind 0.0.0.0:8080 app:app`  (or `python app.py` for dev)
5. Open: http://localhost:8080

## Deploy to Google Cloud Run (recommended)
1. Install gcloud and set project: `gcloud config set project YOUR_PROJECT_ID`
2. Build and push: `gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/password-crack-time-flask`
3. Deploy: `gcloud run deploy password-crack-time-flask --image gcr.io/YOUR_PROJECT_ID/password-crack-time-flask --platform managed --region YOUR_REGION --allow-unauthenticated`
4. Replace `YOUR_PROJECT_ID` and `YOUR_REGION` accordingly.

## Files
- app.py : Flask backend
- requirements.txt : python deps
- Dockerfile : for container deploy
- templates/index.html : frontend UI
- static/js/main.js : frontend JS (calls API)
- static/css/styles.css : styles