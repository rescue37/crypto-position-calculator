# Crypto Position Size Calculator (Web)

A small local web app for crypto traders to calculate **risk-based position size**, **notional**, and **required margin** with leverage.

## Run locally

From this folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

Then open `http://127.0.0.1:5000` in your browser.

## Open from your phone (same Wi‑Fi)

1) Make sure your **Mac and phone are on the same Wi‑Fi**.

2) Start the server so it listens on your local network:

```bash
HOST=0.0.0.0 python3 app.py
```

3) Find your Mac’s local IP (example output: `192.168.0.25`):

```bash
ipconfig getifaddr en0
```

4) On your phone, open:
- `http://YOUR_IP:5000` (example: `http://192.168.0.25:5000`)

## Make it public (other people on the internet)

You have 2 practical options:

### Option A: Temporary public link (tunnel)

- Use a tunnel tool like **Cloudflare Tunnel** or **ngrok** to expose your local server with a public URL.
- This is great for quick sharing, but the link can change and your Mac must stay running.

### Option B: Deploy it (recommended)

Deploy to a free/cheap host like **Render**, **Fly.io**, **Railway**, etc. so it’s always online.

For production, you typically run:

```bash
gunicorn -w 2 -b 0.0.0.0:$PORT app:app
```

Important: if you make it public, consider adding basic rate-limiting and monitoring.

## Deploy (Render) — step by step

1) Create a GitHub repo and push this project.

From this folder:

```bash
git init
git add .
git commit -m "Crypto position size calculator"
git branch -M main
git remote add origin YOUR_GITHUB_REPO_SSH_OR_HTTPS_URL
git push -u origin main
```

2) Go to Render dashboard and create a **New Web Service** from your GitHub repo.

3) Render should detect `render.yaml`. If not, set:
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn -w 2 -b 0.0.0.0:$PORT app:app`

4) Click **Deploy**. After it finishes, Render will give you a public URL you can share.

## What it calculates

- **Risk amount**: `balance * risk%`
- **Position size (coin)**: `risk_amount / |entry - stop|`
- **Notional**: `position_size * entry`
- **Required margin (approx)**: `notional / leverage` (isolated-style approximation)

## Files

- `app.py`: Flask server + `/calculate` API
- `templates/index.html`: UI
- `static/style.css`: styling
- `crypto_position_calculator.py`: shared calculation logic

