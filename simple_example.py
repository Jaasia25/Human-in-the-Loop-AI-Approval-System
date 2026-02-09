"""
SIMPLE EXAMPLE - Easy to Understand
This shows exactly what happens step by step
"""

from agentic_approval_system import (
    create_approval_workflow, 
    State, 
    get_pending_approvals,
    approve_request
)
from datetime import datetime
import time

print("="*70)
print("               SIMPLE HUMAN APPROVAL EXAMPLE")
print("="*70)
print()
print("This script will:")
print("  1. Upload a file")
print("  2. Extract data from it")
print("  3. PAUSE and ask you to approve")
print("  4. Continue after approval")
print()
input("Press Enter to start...")

# STEP 1: Upload a file (simulated)
print("\n" + "="*70)
print("STEP 1: Uploading File")
print("="*70)

my_invoice = {
    "filename": "invoice_2024.pdf",
    "content": """
    INVOICE
    Invoice Number: INV-2024-001
    Date: February 9, 2024
    Amount Due: $1,250.00
    Vendor: Acme Corporation
    """,
    "upload_time": datetime.now().isoformat()
}

print(f"📄 File uploaded: {my_invoice['filename']}")
print(f"   Content preview: {my_invoice['content'][:50]}...")
time.sleep(1)

# STEP 2: Start the workflow
print("\n" + "="*70)
print("STEP 2: Starting AI Extraction")
print("="*70)

workflow = create_approval_workflow()

initial_state = State({
    "task_id": "simple_example_001",
    "uploaded_file": my_invoice
})

print("🤖 AI Agent is analyzing the file...")
time.sleep(1)

# Run the workflow - it will PAUSE at approval step
result_state = workflow.run(initial_state)

# STEP 3: Check what was extracted
print("\n" + "="*70)
print("STEP 3: AI Extracted This Data")
print("="*70)

extracted = result_state.get("extracted_data")
print("📊 Extracted Data:")
import json
print(json.dumps(extracted, indent=2))

# STEP 4: System is now PAUSED
print("\n" + "="*70)
print("STEP 4: ⏸️  SYSTEM PAUSED - WAITING FOR YOUR APPROVAL")
print("="*70)

approval_id = result_state.get("approval_id")
print(f"\n🔔 An approval request has been created!")
print(f"   Approval ID: {approval_id}")
print(f"   Status: PENDING")

print("\n" + "-"*70)
print("NOW DO THIS:")
print("-"*70)
print("1. Make sure you ran: python approval_api.py (in another terminal)")
print("2. Open dashboard.html in your browser")
print("3. You'll see the approval request with the extracted data above")
print("4. Click 'Approve' or 'Reject'")
print("-"*70)

print("\nChecking for pending approvals...")
pending = get_pending_approvals()
print(f"✓ Found {len(pending)} pending approval(s)")

print("\n" + "="*70)
print("WAITING FOR YOUR DECISION IN THE DASHBOARD...")
print("="*70)
print("\nOptions:")
print("  A) Go to dashboard and click Approve")
print("  B) Or run this in Python to approve programmatically:")
print(f"     approve_request('{approval_id}', 'Approved via script')")
print()

# Wait for user input
choice = input("Type 'approve' to approve now, or 'wait' to use dashboard: ").lower()

if choice == 'approve':
    print("\n✅ Approving programmatically...")
    approve_request(approval_id, "Approved via command line")
    
    # STEP 5: Continue the workflow
    print("\n" + "="*70)
    print("STEP 5: Continuing Workflow After Approval")
    print("="*70)
    
    # Re-run to continue after approval
    final_state = workflow.run(result_state)
    
    print("\n" + "="*70)
    print("✅ WORKFLOW COMPLETE!")
    print("="*70)
    print("\nFinal Result:")
    print(f"  - Extraction: {final_state.get('extraction_complete')}")
    print(f"  - Approval: {final_state.get('approval_status')}")
    print(f"  - Processing: {final_state.get('processing_complete')}")
else:
    print("\n⏳ Waiting for you to approve in the dashboard...")
    print("   After you approve, run this script again to see the results!")
    print("\n   Or check the pending approvals with:")
    print("   >>> from agentic_approval_system import get_pending_approvals")
    print("   >>> get_pending_approvals()")

print("\n" + "="*70)
print("DONE!")
print("="*70)
