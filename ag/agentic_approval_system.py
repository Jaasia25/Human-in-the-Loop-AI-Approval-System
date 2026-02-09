from google.adk.agents import Agent, Event, Orchestrator
from datetime import datetime
import json

# ------------------------
# Approval store
# ------------------------
class ApprovalStore:
    def __init__(self):
        self.approvals = {}
    
    def create(self, task_id, data):
        approval_id = f"approval_{task_id}_{int(datetime.now().timestamp())}"
        self.approvals[approval_id] = {
            "id": approval_id,
            "task_id": task_id,
            "data": data,
            "status": "pending",
            "notes": None,
            "created_at": datetime.now().isoformat()
        }
        return approval_id
    
    def update(self, approval_id, status, notes=None):
        if approval_id in self.approvals:
            self.approvals[approval_id]["status"] = status
            self.approvals[approval_id]["notes"] = notes
    
    def get_pending(self):
        return [a for a in self.approvals.values() if a["status"] == "pending"]

approval_store = ApprovalStore()

# ------------------------
# Extraction Agent
# ------------------------
class ExtractionAgent(Agent):
    def run(self, task):
        # Simulate data extraction
        data = {
            "document_type": "Invoice",
            "invoice_number": "2024-001",
            "amount": 1250.0,
            "currency": "USD",
            "date": "2024-02-09",
            "vendor": "Acme Corp"
        }
        print(f"📄 Extraction complete: {json.dumps(data)}")
        return data

# ------------------------
# Processing Agent
# ------------------------
class ProcessingAgent(Agent):
    def run(self, data):
        # Simulate processing
        print(f"🔄 Processing approved data: {json.dumps(data)}")
        result = {"status": "processed", "summary": f"Processed invoice {data['invoice_number']}"}
        print(f"✅ Processing complete: {result}")
        return result

# ------------------------
# Orchestrator Agent
# ------------------------
class OrchestratorAgent(Orchestrator):
    def __init__(self):
        super().__init__()
        self.extraction_agent = ExtractionAgent(name="Extractor")
        self.processing_agent = ProcessingAgent(name="Processor")
    
    def start_workflow(self, task_id, file_content):
        print(f"🚀 Starting workflow for {task_id}")
        
        # Step 1: Extraction
        extracted_data = self.extraction_agent.run({"file_content": file_content})
        
        # Step 2: Create human approval request
        approval_id = approval_store.create(task_id, extracted_data)
        print(f"🔔 Approval requested: {approval_id}")
        
        # Emit event for dashboard
        self.emit_event(Event("approval_requested", {"approval_id": approval_id, "data": extracted_data}))
    
    def handle_human_approval(self, approval_id, decision, notes=None):
        print(f"📝 Human decision received for {approval_id}: {decision.upper()}")
        approval_store.update(approval_id, decision, notes)
        
        # Continue workflow if approved
        if decision.lower() == "approved":
            data = approval_store.approvals[approval_id]["data"]
            self.processing_agent.run(data)
        else:
            print(f"❌ Workflow stopped for {approval_id} due to rejection")

# ------------------------
# Example Run (console)
# ------------------------
if __name__ == "__main__":
    orchestrator = OrchestratorAgent()
    orchestrator.start_workflow("task_001", "Invoice #2024-001, Amount $1,250")
