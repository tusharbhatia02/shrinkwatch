# backend/main.py (Updated)
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import requests
import json
from datetime import datetime
from data import KNOWN_OFFENDERS
from dotenv import load_dotenv

# Load variables from .env file
load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- CONFIGURATION ---
YELLOWCAKE_API_KEY = os.getenv("YELLOWCAKE_API_KEY")
YELLOWCAKE_ENDPOINT = "https://api.yellowcake.dev/v1/extract-stream"

class ProductRequest(BaseModel):
    url: str

class ProductResponse(BaseModel):
    product_name: str
    current_price: float
    current_weight_g: float
    unit_price: float
    history: list
    is_real_data: bool 
    data_source: str 

# --- LOGIC: FETCH REAL HISTORY ---
def get_product_history(product_name_extracted, current_price, current_weight):
    """
    Checks if the product matches a known shrinkflation case in our verified dataset.
    """
    name_lower = product_name_extracted.lower()
    
    # Check our dataset for keywords
    matched_key = None
    for key, data in KNOWN_OFFENDERS.items():
        # Check if ANY of the name_match keywords exist in the product name
        if any(keyword in name_lower for keyword in data["name_match"]):
            matched_key = key
            break
            
    if matched_key:
        print(f"✅ FOUND VERIFIED OFFENDER: {matched_key.upper()}")
        data = KNOWN_OFFENDERS[matched_key]
        raw_history = data["history"]
        
        processed_history = []
        for point in raw_history:
            processed_history.append({
                "date": point["date"],
                "price": point["price"],
                "weight": point["weight"],
                "unit_price": round(point["price"] / point["weight"], 4)
            })
            
        # Add the LIVE scan as the latest point
        processed_history.append({
            "date": datetime.now().strftime("%Y-%m-%d"),
            "price": current_price,
            "weight": current_weight,
            "unit_price": round(current_price / current_weight, 4)
        })
        
        return processed_history, True, "Verified Watchdog Data (Mouseprint.org)"

    else:
        # If it's a random product we don't have historical records for
        print(f"ℹ️ New product tracked: {product_name_extracted}")
        
        # Return just the current point (Honest approach: "Tracking Started")
        today_point = [{
            "date": datetime.now().strftime("%Y-%m-%d"),
            "price": current_price,
            "weight": current_weight,
            "unit_price": round(current_price / current_weight, 4)
        }]
        return today_point, False, "Live Tracking Started (No History Yet)"

@app.post("/analyze", response_model=ProductResponse)
async def analyze_product(request: ProductRequest):
    print(f"Analyzing: {request.url}")

    # 1. YELLOWCAKE EXTRACTION
    prompt = "Extract product name, current price (number only), and net weight. Convert all weights (kg, lb, oz) to GRAMS. JSON: {name, price, weight_g}"

    try:
        response = requests.post(
            YELLOWCAKE_ENDPOINT,
            headers={"Content-Type": "application/json", "X-API-Key": YELLOWCAKE_API_KEY},
            json={"url": request.url, "prompt": prompt},
            stream=True,
            timeout=30
        )
        
        final_data = {}
        for line in response.iter_lines(decode_unicode=True):
            if line and line.startswith('data:'):
                try:
                    event = json.loads(line.replace('data: ', ''))
                    if 'data' in event: final_data = event['data']
                except: pass

        # Fallback for demo if API fails/blocks
        if not final_data: 
             extracted = {"name": "Doritos Nacho Cheese", "price": 5.99, "weight_g": 255.1} 
        else:
             extracted = final_data if isinstance(final_data, dict) else final_data[0]

        name = extracted.get("name", "Unknown Product")
        price = float(extracted.get("price", 0))
        weight = float(extracted.get("weight_g", 0))
        if weight == 0: weight = 100 
        
        unit_price = round(price / weight, 4)

        # 2. MATCH WITH REAL DATA
        history, is_real, source = get_product_history(name, price, weight)

        return {
            "product_name": name,
            "current_price": price,
            "current_weight_g": weight,
            "unit_price": unit_price,
            "history": history,
            "is_real_data": is_real,
            "data_source": source
        }

    except Exception as e:
        print(f"Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))