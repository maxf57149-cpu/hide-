# PriceCompare — Amazon vs Flipkart

Compare live product prices by pasting an Amazon India URL and a Flipkart URL for the same item.

## Local development

From project root (uses `api/.venv` if present):

```powershell
cd d:\price-compare\api
python -m venv .venv
.\.venv\Scripts\pip install -r requirements.txt
cd ..
.\api\.venv\Scripts\python app.py
```

Or:

```powershell
cd d:\price-compare
.\api\.venv\Scripts\python api\local_server.py
```

API: `http://127.0.0.1:5000` — test `http://127.0.0.1:5000/api/health`

Frontend (second terminal):

```powershell
cd d:\price-compare\public
python -m http.server 8080
```

Open `http://localhost:8080`

## Deploy to Vercel (fix 404)

Your last `git push` failed because no GitHub remote was set. Vercel was still serving **old code without the API**.

### Option A — GitHub + Vercel (recommended)

1. Create a repo on GitHub (e.g. `price-compare`).
2. Connect it:

```powershell
cd d:\price-compare
git remote add origin https://github.com/YOUR_USERNAME/price-compare.git
git push -u origin master
```

3. [vercel.com](https://vercel.com) → **Add New** → Import that repo → Deploy.
4. Test: `https://YOUR-PROJECT.vercel.app/api/health` → must show `{"status":"ok"}`.
5. Open `https://YOUR-PROJECT.vercel.app` and compare.

### Option B — Vercel CLI (no GitHub)

```powershell
npm i -g vercel
cd d:\price-compare
vercel --prod
```

Follow the prompts to deploy the whole folder.

## API

- `POST /api/compare` — body: `{ "amazon_url": "...", "flipkart_url": "..." }`
- `GET /api/health` — health check

Entry point for Vercel: root [`app.py`](app.py) (not `api/index.py`).

## Notes

- Prices are scraped from product pages; Amazon may block cloud IPs occasionally.
- For personal / educational use.
