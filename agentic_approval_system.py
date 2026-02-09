# agentic_approval_system.py
"""
Agentic Approval Workflow Integrated with FastAPI Backend
- Extraction via Simulated/LLM agent
- Human approval stored in FastAPI API
- Compatible with dashboard.html
"""

import json
from datetime import datetime
from typing import Dict, Any
import requests

# =======================
# Configuration
# =======================
API_BASE = "http://localhost:5000/api"

# =======================
# Agent Definitions
# =======================

class SimpleResponse:
    def __init__(self, content: str):
        self.content = content

class SimulatedAgent:
    """Simulated agent for testing without LLM"""
    def __init__(self, name: str):
        self.name = name
    
    def run(self, prompt: str) -> SimpleResponse:
        if "extract" in prompt.lower() or "invoice" in prompt.lower():
            return SimpleResponse(json.dumps({
                "document_type": "Invoice",
                "invoice_number": "2024-001",
                "amount": 1250.00,
                "currency": "USD",
                "date": "2024-02-09",
                "vendor": "Acme Corp",
                "confidence": 0.95
            }))
        return SimpleResponse(json.dumps({"status": "processed", "timestamp": datetime.now().isoformat()}))

# =======================
# Workflow State
# =======================
class State(dict):
    def get(self, key, default=None):
        return super().get(key, default)

# =======================
# Workflow Tasks
# =======================

# Agent instance
extraction_agent = SimulatedAgent("DataExtractor")
processing_agent = SimulatedAgent("DataProcessor")

def extract_data_task(state: State) -> State:
    print("📄 Starting data extraction...")
    uploaded_file = state.get("uploaded_file", {})
    prompt = f"Extract info from {uploaded_file.get('filename', 'unknown')}: {uploaded_file.get('content', '')}"
    response = extraction_agent.run(prompt)
    
    try:
        extracted_data = json.loads(response.content)
    except:
        extracted_data = {"raw": response.content}
    
    state["extracted_data"] = extracted_data
    state["extraction_complete"] = True
    print(f"✅ Extraction complete: {json.dumps(extracted_data, indent=2)}")
    return state

def request_human_approval_task(state: State) -> State:
    """Send approval request to API"""
    extracted_data = state.get("extracted_data")
    task_id = state.get("task_id", "unknown")

    response = requests.post(f"{API_BASE}/approvals/create", json={
        "task_id": task_id,
        "extracted_data": extracted_data
    })
    
    print("API Response:", response.status_code, response.text)
    approval_id = response.json().get("approval_id")
    
    print(f"📋 Approval Request Created: {approval_id}")
    
    state["approval_id"] = approval_id
    state["approval_status"] = "pending"
    state["waiting_for_approval"] = True
    return state

def wait_for_approval(state: State) -> State:
    approval_id = state.get("approval_id")

    resp = requests.get(f"{API_BASE}/approvals/{approval_id}")
    data = resp.json()

    if data.get("status") != "success":
        print("⚠️ Approval record not found yet")
        state["waiting_for_approval"] = True
        return state

    approval = data["approval"]
    status = approval["status"]

    if status == "pending":
        print("⏳ Waiting for human approval...")
        state["waiting_for_approval"] = True
        return state

    if status == "approved":
        print("✅ Approved by human")
        state["approval_status"] = "approved"
        state["approved_data"] = approval["extracted_data"]
        state["waiting_for_approval"] = False
        return state

    if status == "rejected":
        print("❌ Rejected by human")
        state["approval_status"] = "rejected"
        state["rejection_reason"] = approval["reviewer_notes"]
        state["waiting_for_approval"] = False
        return state

def process_approved_data_task(state: State) -> State:
    if state.get("approval_status") != "approved":
        print("⚠️ Skipping processing - data not approved")
        return state
    
    print("🔄 Processing approved data...")
    approved_data = state.get("approved_data")
    response = processing_agent.run(f"Process: {json.dumps(approved_data)}")
    state["processed_result"] = response.content
    state["processing_complete"] = True
    print(f"✅ Processing complete: {response.content}")
    return state

# =======================
# Workflow Runner
# =======================

class Workflow:
    def __init__(self, name: str):
        self.name = name
        self.tasks = []
    
    def add_task(self, task_func, name: str):
        self.tasks.append({"function": task_func, "name": name})
    
    def run(self, state: State) -> State:
        for task in self.tasks:
            print(f"\n▶️ Running task: {task['name']}")
            state = task["function"](state)
        return state

def create_workflow() -> Workflow:
    wf = Workflow("AgenticApprovalWorkflow")
    wf.add_task(extract_data_task, "extract_data")
    wf.add_task(request_human_approval_task, "request_approval")
    wf.add_task(wait_for_approval, "wait_approval")
    wf.add_task(process_approved_data_task, "process_data")
    return wf

# =======================
# Main
# =======================
if __name__ == "__main__":
    workflow = create_workflow()
    initial_state = State({
        "task_id": "task_001",
        "uploaded_file": {
            "filename": "invoice_2024.pdf",
            "content": "Invoice #2024-001, Amount: $1,250.00"
        }
    })

    print("🚀 Starting workflow...\n")
    state = workflow.run(initial_state)

    print("\n📊 Workflow finished. Final state:")
    print(json.dumps(state, indent=2))
