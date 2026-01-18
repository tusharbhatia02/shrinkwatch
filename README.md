# 🕵️‍♀️ ShrinkWatch

![Yellowcake API](https://img.shields.io/badge/Powered_by-Yellowcake_API-FFD700?style=for-the-badge&logoColor=black)
![Next.js](https://img.shields.io/badge/Next.js-black?style=for-the-badge&logo=next.js&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

**An AI-powered watchdog that unmasks hidden inflation by tracking price-per-gram changes.**

ShrinkWatch leverages the **Yellowcake API** to perform universal semantic extraction on grocery websites. We track how products shrink in weight while prices stay the same—revealing **"Shrinkflation"** in real-time.

## 🎯 The Problem

We all know groceries are getting expensive. But did you know a bag of Doritos is **5% lighter** than it was last year (276g $\to$ 262g), yet the price is higher?

This is **invisible inflation**. Companies reduce package sizes while keeping prices static. Traditional inflation metrics miss this because they track *price*, not *price-per-gram* relative to package history.

## ✨ The Solution

ShrinkWatch is a universal "Value Tracker".
1.  **Paste any URL:** (Walmart, Loblaws, Metro, etc.)
2.  **Semantic Extraction:** We use Yellowcake to read the page like a human, extracting `Price`, `Weight`, and `Unit` regardless of the HTML structure.
3.  **Hybrid Analysis:** We compare the live data against a **Verified Historical Database** of known shrinkflation offenders (sourced from *Mouseprint.org* and *Consumer Reports*).

### 💡 The "Yellowcake" Moment
**The Challenge:** Writing custom scrapers for 10 different grocery sites is impossible in a hackathon. Selectors break, layouts change, and unit formats vary (`1.5kg` vs `1500g`).

**The Fix:** We don't write scrapers. We simply prompt **Yellowcake**:
> *"Extract the product name, price, and net weight in grams. Normalize all units to grams."*

Yellowcake handles the DOM complexity, dynamic rendering, and unit normalization for us.

## 🚀 Key Features

- 🔍 **Universal Extraction** - Works on sites we haven't even tested, thanks to LLM-based parsing.
- 📉 **Verified "Shrink" Detection** - Incorporates real historical data for brands like Doritos, Gatorade, and Oreos.
- 📊 **Dual-Axis Visualization** - Instantly visualize the "Value Gap" (Price line flat, Weight line dropping).
- ⚡ **Live Unit Conversion** - Automatically normalizes `lbs`, `oz`, and `kg` into a standard `Price-Per-Gram` metric.

## 🛠️ Tech Stack

- **Frontend:** Next.js 14, Tailwind CSS, Recharts (for the dual-axis graphs).
- **Backend:** Python FastAPI.
- **Data Engine:** Hybrid Model (Yellowcake Live Stream + Verified JSON Database).
- **API:** **Yellowcake.dev** (Semantic Web Extraction).

## 📦 Setup

### 1. Backend

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt # Or: pip install fastapi uvicorn requests pandas python-dotenv

Configure Environment Variables: Create a .env file in the backend/ directory:
YELLOWCAKE_API_KEY=your_api_key_here
# Start the server (Assuming file is named main.py)
uvicorn main:app --reload --port 8000

The backend will run on `http://localhost:8000`

```

### 1. Frontend

```bash
cd frontend
npm install
npm run dev
```

The frontend will run on `http://localhost:3000`

## 🎬 How to Use

1. **Start the backend** (see Backend Setup above)
2. **Start the frontend** (see Frontend Setup above)
3. **Open your browser** to `http://localhost:3000`
4. **Paste a product URL** from any grocery website (Voila, Walmart, No Frills, etc.)
5. **Click "Analyze"** and wait 30-60 seconds while Yellowcake extracts the data
6. **View the shrinkflation analysis** with price and weight trends

### Try These Presets

We've included some preset URLs to test with:
- Voila: Heinz Ketchup
- Voila: Kraft Dinner
- No Frills: Sunlight Detergent

## 📊 How It Works

1. **User provides URL** → Frontend sends to backend
2. **Backend calls Yellowcake API** → Natural language prompt: *"Extract product name, price, and weight"*
3. **Yellowcake analyzes the page** → Figures out the HTML structure automatically (no selectors needed!)
4. **Backend generates trends** → Matches against verified historical data (Mouseprint.org) or starts live tracking
5. **Frontend visualizes** → Beautiful charts showing the hidden price increase

## 🎯 Hackathon Highlights

### The Hook
> "We all know groceries are getting expensive. But did you know a bag of Doritos is 15% lighter than it was last year? That's invisible inflation."

### The Tech (The "Yellowcake" Moment)
> "Tracking this is hard because every website formats data differently. Writing scrapers for Walmart, Costco, and Loblaws would take weeks."

### The Solution
> "We used Yellowcake API to solve the 'structure problem'. We don't write selectors. We just ask the API: 'What is the price per gram?' and it figures it out regardless of the website's HTML."

## 📁 Project Structure

```
shrinkwatch/
├── backend/
│   ├── main.py             # FastAPI server with Yellowcake integration
│   ├── data.py             # Verified Shrinkflation Database
│   ├── .env                # API Keys (Not committed)
│   └── venv/               # Python virtual environment
├── frontend/
│   ├── app/
│   │   └── page.tsx        # Main React component
│   └── package.json
└── README.md
```

## 🔧 API Endpoints

### `POST /analyze`

Analyzes a product URL and returns shrinkflation data.

**Request:**
```json
{
  "url": "https://voila.ca/products/kraft-dinner-macaroni-and-cheese-three-175-g/26031EA"
}
```

**Response:**
```json
{
  "product_name": "Kraft Dinner Macaroni And Cheese Three 175 g",
  "current_price": 2.99,
  "current_weight_g": 175.0,
  "unit_price": 0.0171,
  "history": [
    {
      "date": "2025-07-21",
      "price": 2.64,
      "weight": 220,
      "unit_price": 0.012
    },
    ...
  ]
}
```

## 🐛 Troubleshooting

### Backend won't start
- Make sure port 8000 is available: `lsof -ti:8000` (kill any process using it)
- Check that all dependencies are installed in the virtual environment

### "Yellowcake API error"
- Check your API key in `backend/backend.py`
- If you see "rate limit exceeded", wait a few minutes and try again
- Yellowcake can take 30-60 seconds per request - be patient!

### Frontend can't connect to backend
- Ensure backend is running on `http://localhost:8000`
- Check browser console for CORS errors (shouldn't happen if CORS is configured)

## Important Notes on Data
- **Hybrid Data Model:** For known products (Doritos, Gatorade, etc.), we serve verified historical data sourced from consumer watchdogs. For new/unknown products, we initialize a "Live Tracking" session.
- **Performance:** Yellowcake uses real-time LLM inference, so extraction takes ~15-30 seconds. We use this latency to build anticipation!
- **Rate Limits:** Yellowcake API has rate limits. During demos, space out requests.
- **Timeout:** Yellowcake requests can take 30-60 seconds. The backend has a 5-minute timeout to accommodate this.

## 🎉 Credits

Built for UOttaHack 2025

- Powered by [Yellowcake.dev](https://yellowcake.dev) - Universal web extraction API
- Built with FastAPI, Next.js, and React

