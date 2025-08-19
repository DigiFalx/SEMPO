# SEMPO 🚀 — AI Powered Social Media Planner & Scheduler

SEMPO is a free **Hootsuite alternative** that lets you:
- ✅ Schedule posts across multiple platforms (FB, IG, LinkedIn, Twitter, YouTube, TikTok)
- 🤖 Use **OpenAI** to auto-generate captions & hashtags
- 📅 Generate **30-day content calendars**
- 📤 Export calendars as **CSV & ICS** (Google Calendar import)
- 🔄 Auto-refresh weekly via **GitHub Actions**

## Setup

1. Clone this repo:
```bash
git clone https://github.com/DigiFalx/SEMPO.git
cd SEMPO
```

2. Create `.env` from `.env.example` and set your OpenAI API key.

3. Run with Docker:
```bash
docker-compose up --build
```

- Backend → http://localhost:8000
- Frontend → http://localhost:3000

## Weekly Auto Export
GitHub Actions generates a new 30-day AI calendar (CSV + ICS) every Monday and commits it to `/exports`.
