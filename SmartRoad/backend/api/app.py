from __future__ import annotations

import base64
import logging
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from database.db import clear_all_records, fetch_all_records, init_db
from services.pipeline import process_image
from services.cost import get_rates, update_rates

# Setup logging for progress tracking
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

INPUT_DIR = Path("input")
INPUT_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Global progress tracker
progress_state: dict = {
    "status": "idle",
    "progress": 0,
    "message": "",
    "processing_id": None
}


class RateUpdate(BaseModel):
    cement_per_bag: float
    sand_per_m3: float
    aggregate_per_m3: float
    labor_per_m3: float


@app.on_event("startup")
def _startup() -> None:
    init_db()


@app.get("/progress")
def get_progress() -> dict:
    """Get current processing progress"""
    return progress_state


@app.post("/upload")
async def upload(
    file: UploadFile = File(...),
    quick_mode: bool = False,
) -> dict:
    global progress_state
    
    progress_state = {
        "status": "processing",
        "progress": 5,
        "message": "📥 Uploading image...",
        "processing_id": file.filename
    }
    
    filename = Path(file.filename).name
    dest = INPUT_DIR / filename
    content = await file.read()
    dest.write_bytes(content)
    
    progress_state = {
        "status": "processing",
        "progress": 15,
        "message": "🔍 Detecting potholes with YOLO...",
        "processing_id": file.filename
    }

    logger.info(f"Starting pothole detection for {filename}")
    potholes = process_image(
        dest, 
        input_dir=INPUT_DIR, 
        output_dir=OUTPUT_DIR, 
        save_visualization=True,
        skip_depth=quick_mode  # Skip depth estimation in quick mode
    )
    
    progress_state = {
        "status": "processing",
        "progress": 85,
        "message": "🎨 Generating annotated image...",
        "processing_id": file.filename
    }
    
    encoded = ""
    out_img_path = OUTPUT_DIR / (dest.stem + "_out.jpg")
    if out_img_path.exists():
        encoded = base64.b64encode(out_img_path.read_bytes()).decode("utf-8")
    
    progress_state = {
        "status": "complete",
        "progress": 100,
        "message": "✅ Done!",
        "processing_id": None
    }
        
    return {
        "potholes": potholes,
        "annotated_image": f"data:image/jpeg;base64,{encoded}" if encoded else None
    }


@app.get("/records")
def records() -> list[dict]:
    return fetch_all_records()


@app.delete("/records")
def clear_records() -> dict:
    deleted = clear_all_records()
    return {"deleted": int(deleted)}


# Admin endpoints
@app.get("/admin/rates")
def get_current_rates() -> dict:
    """Get current material rates"""
    rates = get_rates()
    return {
        "rates": rates,
        "message": "Current rates retrieved successfully"
    }


@app.post("/admin/update-rates")
def update_material_rates(data: RateUpdate) -> dict:
    """Update material rates (admin only)"""
    success = update_rates(
        cement=data.cement_per_bag,
        sand=data.sand_per_m3,
        aggregate=data.aggregate_per_m3,
        labor=data.labor_per_m3
    )
    
    if success:
        return {
            "message": "Rates updated successfully",
            "rates": get_rates()
        }
    else:
        return {"message": "Failed to update rates"}, 500
