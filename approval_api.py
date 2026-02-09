# approval_api.py

from datetime import datetime
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, Optional
from uuid import uuid4

app = FastAPI(title="Human-in-the-Loop Approval API")

# =========================
# CORS CONFIG
# =========================
origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500",
    "http://localhost:5000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =========================
# DATA STORE (IN-MEMORY)
# =========================
approvals_store: Dict[str, Dict] = {}

# =========================
# MODELS
# =========================
class ApprovalRequest(BaseModel):
    task_id: str
    extracted_data: Dict

class ApprovalDecision(BaseModel):
    notes: Optional[str] = None
    reason: Optional[str] = None

# =========================
# ROUTES
# =========================

@app.post("/api/approvals/create")
def create_approval(req: ApprovalRequest):
    approval_id = str(uuid4())

    approvals_store[approval_id] = {
        "id": approval_id,
        "task_id": req.task_id,
        "extracted_data": req.extracted_data,
        "status": "pending",
        "reviewer_notes": None,
        "created_at": datetime.utcnow().isoformat()
    }


    return {
        "status": "success",
        "approval_id": approval_id,
    }


@app.get("/api/approvals/pending")
def get_pending_approvals():
    pending = [
        approval
        for approval in approvals_store.values()
        if approval["status"] == "pending"
    ]

    return {
        "status": "success",
        "count": len(pending),
        "approvals": pending,
    }


@app.get("/api/approvals/stats")
def approval_stats():
    total = len(approvals_store)
    pending = len([a for a in approvals_store.values() if a["status"] == "pending"])
    approved = len([a for a in approvals_store.values() if a["status"] == "approved"])
    rejected = len([a for a in approvals_store.values() if a["status"] == "rejected"])

    return {
        "status": "success",
        "total": total,
        "pending": pending,
        "approved": approved,
        "rejected": rejected,
    }


@app.get("/api/approvals/{approval_id}")
def get_approval(approval_id: str):
    approval = approvals_store.get(approval_id)

    if not approval:
        return {
            "status": "error",
            "message": "Approval not found",
        }

    return {
        "status": "success",
        "approval": approval,
    }


@app.post("/api/approvals/{approval_id}/approve")
def approve_request(approval_id: str, payload: ApprovalDecision):
    approval = approvals_store.get(approval_id)

    if not approval:
        return {
            "status": "error",
            "message": "Approval not found",
        }

    approval["status"] = "approved"
    approval["reviewer_notes"] = payload.notes

    return {"status": "success"}


@app.post("/api/approvals/{approval_id}/reject")
def reject_request(approval_id: str, payload: ApprovalDecision):
    approval = approvals_store.get(approval_id)

    if not approval:
        return {
            "status": "error",
            "message": "Approval not found",
        }

    approval["status"] = "rejected"
    approval["reviewer_notes"] = payload.reason

    return {"status": "success"}
