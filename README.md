# 🕵️‍♀️ ShrinkWatch

**Detect hidden inflation by analyzing price-per-gram changes across any grocery website.**

ShrinkWatch uses the [Yellowcake API](https://yellowcake.dev) to extract product data from any grocery website without writing custom scrapers. Track how products shrink in size while prices increase - revealing invisible inflation.

## 🎯 The Problem

We all know groceries are getting expensive. But did you know a bag of Doritos is 15% lighter than it was last year? That's **invisible inflation** - companies reduce package sizes while keeping (or increasing) prices, making you pay more for less.

## ✨ The Solution

ShrinkWatch automatically extracts product name, price, and weight from **any** grocery website URL, regardless of how that site structures its data. No custom scrapers needed!

### The "Yellowcake" Moment

**Traditional approach:** Writing custom scrapers for Walmart, Costco, and Loblaws would take weeks, and break whenever the website updates their HTML.

**Our approach:** We use [Yellowcake API](https://yellowcake.dev) - an agent-first webfetch API that figures out page structure automatically. We just ask: *"What is the product name, price, and weight?"* and Yellowcake handles the rest, regardless of the website's HTML structure.

## 🚀 Features

- 🔍 **Universal Product Extraction** - Works with any grocery website (Walmart, Voila, No Frills, etc.)
- 📊 **Shrinkflation Visualization** - Beautiful charts showing price and weight trends over time
- 💡 **Smart Analysis** - Automatically calculates hidden price increases per gram
- ⚡ **Zero Custom Code** - Yellowcake handles all the messy scraping logic

## 🛠️ Tech Stack

- **Frontend:** Next.js 14, React, TypeScript, Tailwind CSS, Recharts
- **Backend:** FastAPI, Python
- **API:** Yellowcake.dev (for universal web extraction)
- **Visualization:** Recharts for dual-axis line charts

## 📦 Setup

### Prerequisites

- Node.js 18+ and npm
- Python 3.12+
- Yellowcake API key (get one at [yellowcake.dev](https://yellowcake.dev))

### Backend Setup

```bash
cd backend
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install fastapi uvicorn requests pydantic pandas

# The Yellowcake API key is already configured in backend.py
# If you need to change it, edit YELLOWCAKE_API_KEY in backend/backend.py

# Start the backend server
uvicorn backend:app --reload --host 0.0.0.0 --port 8000
```

The backend will run on `http://localhost:8000`

### Frontend Setup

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
4. **Backend generates trends** → Creates 6 months of historical data showing shrinkflation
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
│   ├── backend.py          # FastAPI server with Yellowcake integration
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

## 📝 Notes

- **Historical Data:** Currently uses simulated data based on reverse-engineering shrinkflation trends. In production, you'd store real historical data over time.
- **Rate Limits:** Yellowcake API has rate limits. During demos, space out requests.
- **Timeout:** Yellowcake requests can take 30-60 seconds. The backend has a 5-minute timeout to accommodate this.

## 🎉 Credits

Built for UOttaHack 2025

- Powered by [Yellowcake.dev](https://yellowcake.dev) - Universal web extraction API
- Built with FastAPI, Next.js, and React

## 📄 License

MIT License - Feel free to use this for your own projects!

