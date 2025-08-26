from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from dotenv import load_dotenv
import os, uuid

load_dotenv()

app = FastAPI(title="Claimora API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- health ---
@app.get("/healthz")
def health():
    return {"ok": True, "service": "claimora-backend"}

@app.get("/")
def home():
    return {"msg": "Welcome to Claimora API 🚀", "endpoints": ["/healthz", "/claims", "/claims/{id}"]}

# --- claim submission (stub) ---
@app.post("/claims")
async def create_claim(
    full_name: str = Form(...),
    policy_number: str = Form(...),
    incident_desc: str = Form(...),
    amount: float = Form(...),
    doc: Optional[UploadFile] = File(None),
):
    claim_id = str(uuid.uuid4())
    # NOTE: For now, just echo back. In Step 2 we'll call Inya.ai + store to DB.
    return {
        "claim_id": claim_id,
        "status": "RECEIVED",
        "message": "Claim submitted. AI validation will run next.",
        "has_document": bool(doc),
    }

# --- claim status (stub) ---
@app.get("/claims/{claim_id}")
def get_claim(claim_id: str):
    # Placeholder; later we'll fetch from DB/blockchain.
    return {"claim_id": claim_id, "status": "PENDING_VALIDATION"}

# --- webhook from AI agent (stub) ---
@app.post("/webhook/decision")
def webhook_decision(payload: dict):
    # Later: verify signature, write to chain, update status.
    return {"received": True, "next": "log_to_blockchain"}
