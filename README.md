# Google ADK Agentic System with Human Approval

A complete agentic AI system built with Google ADK that extracts data from uploaded files, pauses for human approval, and continues processing after approval is granted.

## 🎯 System Overview

This system implements a **human-in-the-loop** workflow where:

1. **Agent extracts data** from uploaded documents
2. **System pauses** and creates an approval request
3. **Human reviews** via dashboard and approves/rejects
4. **Agent continues processing** only if approved

## 🏗️ Architecture

```
┌─────────────────┐
│  File Upload    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Extraction      │ ◄── AI Agent 1
│ Agent           │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Approval        │
│ Request Created │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  ⏸️ PAUSE       │ ◄── System waits here
│  Wait for Human │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Human Reviews   │ ◄── Dashboard
│ via Dashboard   │
└────────┬────────┘
         │
    ┌────┴────┐
    │         │
    ▼         ▼
┌────────┐ ┌────────┐
│Approve │ │Reject  │
└───┬────┘ └───┬────┘
    │          │
    │          ▼
    │      ┌────────┐
    │      │ Stop   │
    │      │Workflow│
    │      └────────┘
    │
    ▼
┌─────────────────┐
│ Processing      │ ◄── AI Agent 2
│ Agent           │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  ✅ Complete    │
└─────────────────┘
```

## 📁 Project Structure

```
├── agentic_approval_system.py   # Main workflow with agents
├── approval_api.py              # REST API for approvals
├── dashboard.html               # Web dashboard UI
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install google-adk flask flask-cors
```

### 2. Run the System

**Terminal 1 - Start the API:**
```bash
python approval_api.py
```

**Terminal 2 - Run the workflow:**
```bash
python agentic_approval_system.py
```

**Terminal 3 - Open the dashboard:**
```bash
# Open dashboard.html in your browser
# Or serve it with:
python -m http.server 8000
# Then open: http://localhost:8000/dashboard.html
```

## 🔑 Key Components

### 1. Approval Store (`ApprovalStore`)

Manages approval requests in memory. In production, replace with:
- **Google Cloud Firestore** for persistent storage
- **PostgreSQL/MySQL** for relational data
- **Redis** for fast in-memory access

```python
approval_store = ApprovalStore()
approval_id = approval_store.create_approval_request(task_id, extracted_data)
```

### 2. Extraction Agent

Analyzes uploaded documents and extracts structured data:

```python
extraction_agent = Agent(
    name="DataExtractor",
    model="gemini-2.0-flash-exp",
    instruction="Extract key information from documents..."
)
```

### 3. Processing Agent

Processes approved data after human approval:

```python
processing_agent = Agent(
    name="DataProcessor",
    model="gemini-2.0-flash-exp",
    instruction="Validate and transform approved data..."
)
```

### 4. Workflow Tasks

The system has 4 sequential tasks:

1. **`extract_data_task`** - Extract data from file
2. **`request_human_approval_task`** - Create approval request & PAUSE
3. **`wait_for_approval`** - Wait for human decision
4. **`process_approved_data_task`** - Process if approved

## 🎛️ Dashboard API Endpoints

### Get Pending Approvals
```bash
GET /api/approvals/pending
```

### Get Specific Approval
```bash
GET /api/approvals/{approval_id}
```

### Approve Request
```bash
POST /api/approvals/{approval_id}/approve
Content-Type: application/json

{
  "notes": "Data looks good"
}
```

### Reject Request
```bash
POST /api/approvals/{approval_id}/reject
Content-Type: application/json

{
  "reason": "Incorrect extraction"
}
```

### Get Statistics
```bash
GET /api/approvals/stats
```

## 💻 Usage Examples

### Example 1: Basic Workflow

```python
from agentic_approval_system import create_approval_workflow, State
from datetime import datetime

# Create workflow
workflow = create_approval_workflow()

# Prepare initial state with uploaded file
initial_state = State({
    "task_id": "invoice_001",
    "uploaded_file": {
        "filename": "invoice.pdf",
        "content": "Invoice data...",
        "upload_time": datetime.now().isoformat()
    }
})

# Run workflow (will pause at approval step)
result_state = workflow.run(initial_state)

# System is now waiting for human approval
approval_id = result_state.get("approval_id")
print(f"Waiting for approval: {approval_id}")
```

### Example 2: Programmatic Approval

```python
from agentic_approval_system import approve_request, reject_request

# Approve
approve_request(approval_id, "Extraction verified")

# Or reject
reject_request(approval_id, "Amounts don't match original")
```

### Example 3: API Integration

```python
import requests

# Get pending approvals
response = requests.get('http://localhost:5000/api/approvals/pending')
pending = response.json()

# Approve via API
approval_id = pending['approvals'][0]['id']
requests.post(
    f'http://localhost:5000/api/approvals/{approval_id}/approve',
    json={"notes": "Approved programmatically"}
)
```

## 🔄 Integration Patterns

### Pattern 1: Webhook-Based Continuation

```python
# In your workflow
def wait_for_approval(state: State) -> State:
    approval_id = state.get("approval_id")
    
    # Register webhook
    register_webhook(approval_id, callback_url="/api/continue-workflow")
    
    # Pause here until webhook is triggered
    state["waiting_for_approval"] = True
    return state

# Webhook handler
@app.route('/api/continue-workflow', methods=['POST'])
def continue_workflow():
    data = request.json
    approval_id = data['approval_id']
    
    # Resume workflow
    resume_workflow(approval_id)
```

### Pattern 2: Message Queue

```python
from google.cloud import pubsub_v1

def request_human_approval_task(state: State) -> State:
    # Publish to Pub/Sub
    publisher = pubsub_v1.PublisherClient()
    topic_path = publisher.topic_path(project_id, 'approval-requests')
    
    message_data = json.dumps({
        "approval_id": approval_id,
        "extracted_data": extracted_data
    })
    
    publisher.publish(topic_path, message_data.encode())
    
    # Wait for approval message
    state["waiting_for_approval"] = True
    return state
```

### Pattern 3: Database Polling

```python
import time

def wait_for_approval(state: State) -> State:
    approval_id = state.get("approval_id")
    
    # Poll database every 5 seconds
    while True:
        approval = db.get_approval(approval_id)
        
        if approval['status'] != 'pending':
            state['approval_status'] = approval['status']
            state['waiting_for_approval'] = False
            break
        
        time.sleep(5)
    
    return state
```

## 🎨 Customizing the Dashboard

The dashboard is a simple HTML file that you can customize:

```html
<!-- Change colors -->
<style>
    .header {
        background: linear-gradient(135deg, #your-color-1, #your-color-2);
    }
</style>

<!-- Add custom fields -->
<div class="approval-card">
    <div class="custom-field">
        Priority: ${approval.priority}
    </div>
</div>
```

## 🔒 Production Considerations

### 1. Authentication & Authorization

```python
from flask_jwt_extended import jwt_required, get_jwt_identity

@app.route('/api/approvals/<approval_id>/approve', methods=['POST'])
@jwt_required()
def approve_approval(approval_id):
    user_id = get_jwt_identity()
    # Check if user has approval permissions
    if not has_approval_permission(user_id):
        return jsonify({"error": "Unauthorized"}), 403
    # ... rest of code
```

### 2. Persistent Storage

```python
from google.cloud import firestore

class FirestoreApprovalStore:
    def __init__(self):
        self.db = firestore.Client()
        self.collection = self.db.collection('approvals')
    
    def create_approval_request(self, task_id, extracted_data):
        approval_ref = self.collection.document()
        approval_ref.set({
            "task_id": task_id,
            "extracted_data": extracted_data,
            "status": "pending",
            "created_at": firestore.SERVER_TIMESTAMP
        })
        return approval_ref.id
```

### 3. Notifications

```python
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail

def send_approval_notification(approval_id, approvers):
    message = Mail(
        from_email='system@yourcompany.com',
        to_emails=approvers,
        subject='New Approval Request',
        html_content=f'<strong>Please review approval {approval_id}</strong>'
    )
    
    sg = SendGridAPIClient(os.environ.get('SENDGRID_API_KEY'))
    sg.send(message)
```

### 4. Audit Logging

```python
def log_approval_action(approval_id, action, user_id):
    audit_log = {
        "timestamp": datetime.now().isoformat(),
        "approval_id": approval_id,
        "action": action,
        "user_id": user_id
    }
    db.collection('audit_logs').add(audit_log)
```

## 🧪 Testing

```python
import unittest

class TestApprovalWorkflow(unittest.TestCase):
    def test_extraction(self):
        state = State({"uploaded_file": {...}})
        result = extract_data_task(state)
        self.assertIn("extracted_data", result)
    
    def test_approval_creation(self):
        state = State({"extracted_data": {...}})
        result = request_human_approval_task(state)
        self.assertIn("approval_id", result)
    
    def test_approve_workflow(self):
        # Create approval
        approval_id = "test_123"
        
        # Approve
        approve_request(approval_id, "Test approval")
        
        # Verify
        approval = approval_store.get_approval(approval_id)
        self.assertEqual(approval['status'], 'approved')
```

## 📊 Monitoring

### Key Metrics to Track

1. **Approval Rate** - % of requests approved
2. **Average Wait Time** - Time from request to decision
3. **Processing Time** - Total workflow duration
4. **Rejection Reasons** - Common reasons for rejection

### Example Monitoring

```python
from prometheus_client import Counter, Histogram

approval_counter = Counter('approvals_total', 'Total approvals', ['status'])
approval_time = Histogram('approval_wait_seconds', 'Approval wait time')

# In your code
approval_counter.labels(status='approved').inc()
approval_time.observe(wait_duration)
```

## 🤝 Contributing

Feel free to extend this system with:
- More sophisticated agents
- Advanced approval workflows (multi-level, conditional)
- Real-time notifications
- Mobile app integration
- Role-based access control

## 📝 License

MIT License - Use freely in your projects!

## 🆘 Troubleshooting

**Issue: Workflow doesn't pause**
- Ensure `waiting_for_approval` is set to `True` in state
- Check retry_on_condition is configured correctly

**Issue: Dashboard doesn't load approvals**
- Verify API is running on port 5000
- Check CORS settings
- Confirm API_BASE URL in dashboard.html

**Issue: Approvals not resuming**
- Ensure approval status is updated in store
- Check webhook/polling mechanism is working
- Verify state is passed correctly between tasks

## 📞 Support

For issues or questions, please refer to:
- Google ADK Documentation: https://ai.google.dev/adk
- This README
- Code comments in the source files
