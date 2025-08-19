📘 SEMPO — AI Powered Social Media Planner & Scheduler

SEMPO is a free Hootsuite alternative built with FastAPI + React + PostgreSQL + OpenAI.

🛠️ Features

✅ Schedule posts across multiple platforms (FB, IG, LinkedIn, Twitter, YouTube, TikTok)

🤖 AI Captions & Hashtags via OpenAI

📅 Generate 30-day content calendars

📤 Export calendars as CSV + ICS (Google Calendar)

🔄 Weekly auto-refresh calendars with GitHub Actions

🔧 Installation Guide (Step by Step)

This section assumes a fresh machine.

1️⃣ Install Git

Windows → Download Git for Windows

Mac → Install via Homebrew
:

brew install git


Linux (Ubuntu/Debian):

sudo apt update
sudo apt install git -y


Check:

git --version

2️⃣ Install Docker & Docker Compose

Windows/Mac → Install Docker Desktop

Linux:

sudo apt update
sudo apt install docker.io docker-compose -y
sudo systemctl enable docker --now


Check:

docker --version
docker-compose --version

3️⃣ Install Node.js & npm (for frontend builds)

Windows/Mac → Install Node.js LTS

Linux (Ubuntu/Debian):

curl -fsSL https://deb.nodesource.com/setup_lts.x | sudo -E bash -
sudo apt install -y nodejs


Check:

node -v
npm -v

4️⃣ Clone Repo
git clone https://github.com/DigiFalx/SEMPO.git
cd SEMPO

5️⃣ Setup Environment Variables

Duplicate .env.example → .env:

cp .env.example .env


Edit .env and set:

DB_NAME=sempo
DB_USER=postgres
DB_PASS=password
DB_HOST=db
OPENAI_API_KEY=sk-proj-xxxxxxxx   # <-- your OpenAI key here


⚠️ Never commit .env to GitHub (already ignored by .gitignore).

6️⃣ Run with Docker

Start all services:

docker-compose up --build


This launches:

Backend (FastAPI) → http://localhost:8000

Frontend (React) → http://localhost:3000

Database (Postgres) → running in Docker

Check running containers:

docker ps


Stop services:

docker-compose down

7️⃣ Database Setup

Schema is inside database/schema.sql.

Re-run schema manually if needed:
docker exec -it sempo-db-1 psql -U postgres -d sempo -f /database/schema.sql

Connect with pgAdmin/DBeaver:

Host: localhost

Port: 5432

User: postgres

Password: password

DB: sempo

8️⃣ Backend (FastAPI)

Runs on → http://localhost:8000

API Docs:

Swagger → http://localhost:8000/docs

ReDoc → http://localhost:8000/redoc

Example API call (caption generator):

curl -X POST http://localhost:8000/ai/caption \
 -H "Content-Type: application/json" \
 -d '{"idea":"Luxury perfume launch"}'

9️⃣ Frontend (React)

Runs on → http://localhost:3000

If you want to run manually (without Docker):

cd frontend
npm install
npm start

🔟 OpenAI Setup

You already have your API key:

OPENAI_API_KEY=sk-proj-xxxxxxxxxxxx


This enables:

AI captions (/ai/caption)

AI 30-day calendar (/ai/calendar)

AI export CSV/ICS (/ai/export/...)

1️⃣1️⃣ GitHub Actions (Weekly AI Calendar Export)

📂 .github/workflows/auto-export.yml runs every Monday 6AM UTC:

Calls OpenAI → builds 30-day calendar

Commits CSV + ICS to /exports

Setup GitHub Secrets

Go to repo → Settings → Secrets → Actions → Add:

OPENAI_API_KEY

1️⃣2️⃣ Google Calendar Import

Download exports/calendar.ics

Go to Google Calendar

Settings → Import & Export → Import .ics file

SEMPO calendar will appear

🏁 Quick Start Summary
# 1. Install Docker, Git, Node
# 2. Clone repo
git clone https://github.com/DigiFalx/SEMPO.git
cd SEMPO

# 3. Setup env
cp .env.example .env
# add your OpenAI key

# 4. Run with Docker
docker-compose up --build

# 5. Open:
Frontend → http://localhost:3000
Backend → http://localhost:8000/docs
DB → postgres://postgres:password@localhost:5432/sempo

📌 Roadmap

 Add real API posting (FB, IG, LinkedIn, Twitter, YouTube, TikTok)

 Bulk upload posts via CSV

 Analytics Dashboard

 Multi-user teams
