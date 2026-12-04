# Student Marks Predictor (Flask + Scikit-Learn + Docker)

A machine learning web application built with **Flask** and **Scikit-Learn** (`LinearRegression`) that forecasts student marks from study hours. Includes a dark glassmorphic UI, live slider and presets, SVG linear trend line, score donut, recent runs history, and **Docker** support.

## UI Screenshots

### Dashboard View
![Dashboard UI](UI%20Outcome/Dashboard%20UL.png)

### Active Prediction View
![Working UI](UI%20Outcome/Working%20UL.png)

## Project Structure

```text
student ml app/
├── .vscode/
│   └── launch.json
├── model/
│   └── student_model.pkl
├── static/
│   └── style.css
├── templates/
│   └── index.html
├── UI Outcome/
│   ├── Dashboard UL.png
│   └── Working UL.png
├── venv/
├── .dockerignore
├── app.py
├── Dockerfile.vercel
├── requirements.txt
├── README.md
└── train.py
```

## Run Locally

```powershell
cd "C:\Users\Aaqeeb Mushtaq\Desktop\PYTHON\student ml app"
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python train.py
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Run with Docker

```powershell
docker build -f Dockerfile.vercel -t student-ml-app .
docker run -p 8081:8080 student-ml-app
```

Open `http://127.0.0.1:8081` and press `Ctrl + F5` if needed. Rebuild with `docker build` after code changes and remove old containers in Docker Desktop if a port is busy.

## Key Fixes Done

- Cleaned up `static/style.css`, `templates/index.html`, and `UI Outcome/` screenshots.
- Enabled Intel VT-x virtualization in BIOS, freed `C:` drive space (`ERROR_DISK_FULL`), and fixed WSL via `wsl --shutdown` and `wsl --update`.
- Resolved Docker port conflicts (`8080` / `8081`) and closed Jinja `{% endif %}` blocks cleanly.

## Push to GitHub

```powershell
git init
git add .
git commit -m "Add Student Marks Predictor Flask ML app with Docker"
git branch -M main
git remote add origin <YOUR_GITHUB_REPOSITORY_URL>
git push -u origin main
```