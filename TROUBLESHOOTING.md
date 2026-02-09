# TROUBLESHOOTING: Dashboard Shows Nothing

Let's fix this step by step!

## 🔍 Step 1: Run the Debug Script

```bash
cd D:\D-Ready\approval
python debug_system.py
```

This will:
- ✅ Test if imports work
- ✅ Create test approval data
- ✅ Check if API is running
- ✅ Show you what's in the system

**Expected output:**
```
[1/6] Checking imports...
✅ Imports successful

[2/6] Checking approval store...
✅ Approval store working

[3/6] Creating test approval...
✅ Created approval: approval_debug_test_xxx

[5/6] Testing API connection...
✅ API is running!
   API reports 4 pending approvals
```

---

## 🔍 Step 2: Test the Dashboard Itself

Open `test_dashboard.html` in your browser (not the regular dashboard.html yet)

**You should see:**
- Two test approval cards with fake data
- Green box saying "API Connected Successfully" (if API is running)
- OR red box with instructions (if API is not running)

**If you see the test cards:** ✅ Your browser works!
**If you don't see anything:** Your browser might be blocking JavaScript

---

## 🔍 Step 3: Check the API is Running

### Terminal Check:
Make sure you have a terminal running:
```bash
python approval_api.py
```

You should see:
```
🚀 Starting Approval Dashboard API...
📊 Dashboard API running on http://localhost:5000
 * Running on http://0.0.0.0:5000
```

### Browser Check:
Open: http://localhost:5000/api/approvals/pending

You should see JSON like:
```json
{
  "status": "success",
  "count": 0,
  "approvals": []
}
```

**If you get "connection refused":** API is not running
**If you see JSON:** ✅ API is working!

---

## 🔍 Step 4: Check Browser Console

Open the dashboard.html and:
1. Press **F12** (opens Developer Tools)
2. Click the **Console** tab
3. Look for errors (red text)

### Common Errors:

**Error:** `CORS policy: No 'Access-Control-Allow-Origin'`
**Fix:** Make sure `flask-cors` is installed:
```bash
pip install flask-cors
```

**Error:** `Failed to fetch` or `Network error`
**Fix:** API is not running, start it with:
```bash
python approval_api.py
```

**Error:** `Unexpected token < in JSON`
**Fix:** API returned HTML instead of JSON (probably an error page)
Check the API terminal for error messages

---

## 🔍 Step 5: Create Test Data Manually

Run this in a NEW terminal (keep API running):

```bash
cd D:\D-Ready\approval
python
```

Then in Python:
```python
from agentic_approval_system import approval_store

# Create test approval
approval_id = approval_store.create_approval_request(
    "manual_test",
    {"invoice": "TEST-001", "amount": 999.99}
)

print(f"Created: {approval_id}")

# Check it exists
from agentic_approval_system import get_pending_approvals
pending = get_pending_approvals()
print(f"Total pending: {len(pending)}")
```

Now refresh the dashboard - you should see this approval!

---

## 🔍 Step 6: Check Dashboard HTML

Open `dashboard.html` in a text editor and find this line (around line 170):

```javascript
const API_BASE = 'http://localhost:5000/api';
```

Make sure it says `localhost:5000` (not a different port)

---

## 📋 Quick Checklist

Run through this checklist:

- [ ] **Terminal 1 is running:** `python approval_api.py` 
- [ ] **API responds:** Visit http://localhost:5000/api/health
- [ ] **Flask-CORS installed:** `pip install flask-cors`
- [ ] **Test data created:** Run `python debug_system.py`
- [ ] **Dashboard opened:** Open `dashboard.html` in browser
- [ ] **Browser console checked:** Press F12, look for errors
- [ ] **Page refreshed:** Press Ctrl+F5 (hard refresh)

---

## 🚀 Complete Fresh Start

If nothing works, try this complete reset:

### 1. Stop everything:
- Close all terminals
- Close browser

### 2. Fresh start:

**Terminal 1:**
```bash
cd D:\D-Ready\approval
python approval_api.py
```

Wait for: `Running on http://0.0.0.0:5000`

**Terminal 2:**
```bash
cd D:\D-Ready\approval
python debug_system.py
```

This creates test data.

**Browser:**
1. Open http://localhost:5000/api/approvals/pending
2. You should see JSON with approval data
3. Open `dashboard.html`
4. You should see the approvals!

---

## 🎯 Still Not Working?

Share this information:

1. **What you see when you run:** `python debug_system.py`
2. **What you see in browser console** (F12 > Console)
3. **What you see when you visit:** http://localhost:5000/api/approvals/pending
4. **Screenshot of the dashboard** (even if empty)

---

## 💡 Quick Test Command

Try this one-liner to test everything:

```bash
python debug_system.py && start test_dashboard.html
```

This will:
1. Create test data
2. Open the test dashboard
3. Show you if everything works

The test dashboard will tell you exactly what's wrong!
