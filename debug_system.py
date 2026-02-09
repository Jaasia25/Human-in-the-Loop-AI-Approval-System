"""
DEBUG SCRIPT - Check if everything is working
Run this to diagnose issues
"""

import sys
import time

print("="*70)
print("DEBUGGING THE APPROVAL SYSTEM")
print("="*70)

# Step 1: Check imports
print("\n[1/6] Checking imports...")
try:
    from agentic_approval_system import (
        approval_store,
        create_approval_workflow,
        State,
        get_pending_approvals,
        approve_request
    )
    print("✅ Imports successful")
except Exception as e:
    print(f"❌ Import failed: {e}")
    sys.exit(1)

# Step 2: Check approval store
print("\n[2/6] Checking approval store...")
print(f"   Store has {len(approval_store.approvals)} approvals")
print("✅ Approval store working")

# Step 3: Create a test approval
print("\n[3/6] Creating test approval...")
from datetime import datetime
approval_id = approval_store.create_approval_request(
    "debug_test",
    {"test": "data", "amount": 100}
)
print(f"✅ Created approval: {approval_id}")

# Step 4: Check if we can retrieve it
print("\n[4/6] Checking retrieval...")
pending = get_pending_approvals()
print(f"✅ Found {len(pending)} pending approval(s)")
if len(pending) > 0:
    print(f"   First approval ID: {pending[0]['id']}")
    print(f"   Status: {pending[0]['status']}")

# Step 5: Test API connection
print("\n[5/6] Testing API connection...")
try:
    import requests
    response = requests.get('http://localhost:5000/api/approvals/pending', timeout=2)
    if response.status_code == 200:
        data = response.json()
        print(f"✅ API is running!")
        print(f"   API reports {data['count']} pending approvals")
    else:
        print(f"❌ API returned status {response.status_code}")
except requests.exceptions.ConnectionError:
    print("❌ Cannot connect to API!")
    print("   Make sure you're running: python approval_api.py")
except Exception as e:
    print(f"❌ API test failed: {e}")

# Step 6: Create more test data
print("\n[6/6] Creating more test approvals for dashboard...")
test_approvals = [
    {"task": "invoice_001", "data": {"invoice": "INV-001", "amount": 1500}},
    {"task": "receipt_002", "data": {"receipt": "REC-002", "total": 89.99}},
    {"task": "contract_003", "data": {"contract": "CON-003", "value": 50000}}
]

for item in test_approvals:
    aid = approval_store.create_approval_request(item["task"], item["data"])
    print(f"   ✓ Created: {aid}")

print("\n" + "="*70)
print("SUMMARY")
print("="*70)
pending = get_pending_approvals()
print(f"Total pending approvals: {len(pending)}")
print("\nApproval IDs:")
for i, approval in enumerate(pending, 1):
    print(f"  {i}. {approval['id']}")

print("\n" + "="*70)
print("NEXT STEPS:")
print("="*70)
print("1. Make sure API is running: python approval_api.py")
print("2. Open dashboard.html in browser")
print("3. Check browser console (F12) for errors")
print("4. The dashboard should show the approvals listed above")
print("\nIf dashboard is still empty:")
print("  - Check browser console (F12 > Console tab)")
print("  - Verify the API URL in dashboard.html is http://localhost:5000")
print("  - Try refreshing the page")
print("="*70)
