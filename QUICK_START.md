# Quick Start Guide - Human Approval System

## 🎯 What This System Does

1. You upload a file (invoice, receipt, etc.)
2. AI extracts data from it
3. System **PAUSES** and shows you the extracted data
4. You review and click **Approve** or **Reject**
5. If approved, AI continues processing
6. If rejected, workflow stops

---

## 📋 Step-by-Step Instructions

### STEP 1: Install Dependencies

Open your terminal in the `D:\D-Ready\approval` folder and run:

```bash
pip install flask flask-cors
```

---

### STEP 2: Start the API Server

In **Terminal 1**, run:

```bash
python approval_api.py
```

You should see:
```
🚀 Starting Approval Dashboard API...
📊 Dashboard API running on http://localhost:5000

Available endpoints:
  GET  /api/approvals/pending
  GET  /api/approvals/<id>
  POST /api/approvals/<id>/approve
  POST /api/approvals/<id>/reject
  GET  /api/approvals/stats

 * Running on http://0.0.0.0:5000
```

✅ **Leave this terminal running!** Don't close it.

---

### STEP 3: Run a Demo Workflow

Open **Terminal 2** (new terminal window) and run:

```bash
python demo.py
```

This will:
- Simulate uploading a file
- Extract data using AI
- Create an approval request
- Show you the extracted data

You'll see something like:

```
╔══════════════════════════════════════════════════════════════════╗
║          Google ADK Agentic System - Human Approval Demo          ║
╚══════════════════════════════════════════════════════════════════╝

Press Enter to start Demo 1 (Successful Workflow)...
```

Press Enter, and you'll see:

```
📄 Starting data extraction...
✅ Extraction complete: {
  "document_type": "Invoice",
  "invoice_number": "2024-001",
  "amount": 1250.00,
  ...
}

⏸️  PAUSING FOR HUMAN APPROVAL...

============================================================
🔔 NOTIFICATION: New approval request in dashboard
============================================================
Approval ID: approval_demo_001_1707489234
Status: PENDING

Please review and approve/reject this extraction.
============================================================
```

✅ **The workflow is now PAUSED**, waiting for you!

---

### STEP 4: Open the Dashboard

1. Open your web browser
2. Navigate to the `D:\D-Ready\approval` folder
3. Double-click `dashboard.html` OR
4. Go to: `file:///D:/D-Ready/approval/dashboard.html`

You should see:

```
┌─────────────────────────────────────────────────┐
│ 🤖 Approval Dashboard                           │
│ Review and manage AI extraction requests        │
│                                                 │
│ Pending: 1  │ Approved: 0  │ Rejected: 0       │
└─────────────────────────────────────────────────┘

🔔 New approval requests! You have pending items to review.

┌─────────────────────────────────────────────────┐
│ approval_demo_001_1707489234           [PENDING]│
│                                                 │
│ Extracted Data:                                 │
│ {                                               │
│   "document_type": "Invoice",                   │
│   "invoice_number": "2024-001",                 │
│   "amount": 1250.00,                            │
│   "currency": "USD"                             │
│ }                                               │
│                                                 │
│ [✓ Approve]  [✗ Reject]                        │
└─────────────────────────────────────────────────┘
```

---

### STEP 5: Approve or Reject

Click one of these buttons:

**Option A: Approve**
1. Click **✓ Approve**
2. Optional: Add notes like "Data looks good"
3. Watch Terminal 2 continue processing!

**Option B: Reject**
1. Click **✗ Reject**
2. Enter reason: "Amount doesn't match"
3. Watch Terminal 2 stop the workflow!

---

## 🔄 What Happens Next?

### If You Approved:
Terminal 2 will show:
```
✅ APPROVED! Continuing workflow...
🔄 Processing approved data...
✅ Processing complete!

✨ WORKFLOW COMPLETED SUCCESSFULLY
```

### If You Rejected:
Terminal 2 will show:
```
❌ REJECTED! Stopping workflow...
🛑 Workflow TERMINATED due to rejection
```

---

## 📸 Visual Flow

```
Terminal 1 (API)          Terminal 2 (Workflow)       Browser (Dashboard)
     |                           |                            |
     |  Running API...           |                            |
     |                           |  Upload file               |
     |                           |  Extract data              |
     |                           |    ↓                       |
     |  ← Create approval        |  PAUSE ⏸️                   |
     |                           |    ↓                       |
     |  → Send to dashboard      |  Waiting...                |  ← Show approval
     |                           |  Waiting...                |     request
     |                           |  Waiting...                |
     |  ← Human clicks Approve   |                            |  Human clicks
     |                           |  ← APPROVED! ✅            |    [Approve]
     |                           |  Continue processing       |
     |                           |  ✅ Complete!               |
```

---

## 🧪 Testing Your Own Files

To extract from your own files, modify `demo.py`:

```python
# Find this section in demo.py:
uploaded_file = {
    "filename": "YOUR_FILE.pdf",  # ← Change this
    "content": "Your file content here",  # ← Add your content
    "upload_time": datetime.now().isoformat()
}
```

Or create a new script:

```python
from agentic_approval_system import create_approval_workflow, State
from datetime import datetime

# Your file
my_file = {
    "filename": "my_invoice.pdf",
    "content": "Invoice #123, Amount: $500",
    "upload_time": datetime.now().isoformat()
}

# Create workflow
workflow = create_approval_workflow()

# Run it
state = State({
    "task_id": "my_task_001",
    "uploaded_file": my_file
})

result = workflow.run(state)
print(f"Approval needed: {result.get('approval_id')}")

# Now go to dashboard and approve!
```

---

## ❓ Troubleshooting

### Problem: Dashboard shows "Loading..."
**Solution:** Make sure Terminal 1 (API) is running

### Problem: No approvals in dashboard
**Solution:** 
1. Check Terminal 2 ran and created an approval
2. Refresh the dashboard page
3. Check the API is on http://localhost:5000

### Problem: "Connection refused" error
**Solution:** Make sure you started `approval_api.py` in Terminal 1

### Problem: Dashboard buttons don't work
**Solution:** 
1. Open browser console (F12)
2. Check for CORS errors
3. Make sure both terminals are in the same folder

---

## 🎯 Summary

```
Terminal 1: python approval_api.py        (API Server - keep running)
Terminal 2: python demo.py                (Creates approval requests)
Browser:    Open dashboard.html           (Review & approve/reject)
```

That's it! The system is designed to pause and wait for you to make a decision in the dashboard.
