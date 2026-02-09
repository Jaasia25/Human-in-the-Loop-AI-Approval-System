"""
Simple Demo: Agentic System with Human Approval
Run this to see the complete workflow in action
"""

import time
import json
from datetime import datetime
from agentic_approval_system import (
    create_approval_workflow,
    approve_request,
    reject_request,
    get_pending_approvals,
    ApprovalStatus,
    approval_store
)

class State(dict):
    """Simple state implementation"""
    pass


def print_separator(char="=", length=70):
    print(char * length)


def print_section(title):
    print(f"\n{'='*70}")
    print(f"  {title}")
    print(f"{'='*70}\n")


def simulate_human_approval(approval_id, should_approve=True, delay=2):
    """Simulate a human reviewing and approving/rejecting"""
    print(f"👤 Simulating human review (waiting {delay}s)...")
    time.sleep(delay)
    
    if should_approve:
        print("✅ Human APPROVED the request")
        approve_request(approval_id, "Data extraction looks accurate")
    else:
        print("❌ Human REJECTED the request")
        reject_request(approval_id, "Data doesn't match source document")


def demo_successful_workflow():
    """Demo: Complete workflow with approval"""
    
    print_section("DEMO 1: Successful Workflow with Approval")
    
    # Step 1: Upload file
    print("📤 Step 1: Uploading file...")
    uploaded_file = {
        "filename": "invoice_2024_001.pdf",
        "content": "Invoice #2024-001\nAmount: $1,250.00\nDate: 2024-02-09\nVendor: Acme Corp",
        "upload_time": datetime.now().isoformat()
    }
    print(f"   File: {uploaded_file['filename']}")
    print(f"   Content preview: {uploaded_file['content'][:50]}...")
    
    # Step 2: Start workflow
    print("\n🚀 Step 2: Starting agentic workflow...")
    
    initial_state = State({
        "task_id": "demo_001",
        "uploaded_file": uploaded_file
    })
    
    # Note: In real Google ADK, this would actually call the agents
    # For demo purposes, we'll simulate the extraction
    print("   🤖 Agent: Analyzing document...")
    time.sleep(1)
    
    extracted_data = {
        "document_type": "Invoice",
        "invoice_number": "2024-001",
        "amount": 1250.00,
        "currency": "USD",
        "date": "2024-02-09",
        "vendor": "Acme Corp"
    }
    
    print("   ✅ Extraction complete!")
    print(f"\n   Extracted Data:")
    print(f"   {json.dumps(extracted_data, indent=6)}")
    
    # Step 3: Create approval request
    print("\n⏸️  Step 3: PAUSING for human approval...")
    approval_id = approval_store.create_approval_request("demo_001", extracted_data)
    
    print(f"\n   📋 Approval Request Created")
    print(f"   ID: {approval_id}")
    print(f"   Status: PENDING")
    
    print("\n   🔔 NOTIFICATION sent to dashboard")
    print("   Dashboard URL: http://localhost:8000/dashboard.html")
    
    # Step 4: Human reviews
    print("\n👤 Step 4: Human reviews via dashboard...")
    pending = get_pending_approvals()
    print(f"   Pending approvals in queue: {len(pending)}")
    
    # Simulate human approval
    simulate_human_approval(approval_id, should_approve=True, delay=2)
    
    # Step 5: Continue processing
    print("\n🔄 Step 5: Continuing workflow after approval...")
    approval = approval_store.get_approval(approval_id)
    
    if approval['status'] == ApprovalStatus.APPROVED.value:
        print("   🤖 Agent: Processing approved data...")
        time.sleep(1)
        
        processed_result = {
            "status": "success",
            "invoice_id": extracted_data['invoice_number'],
            "amount_validated": True,
            "recorded_in_system": True,
            "timestamp": datetime.now().isoformat()
        }
        
        print("   ✅ Processing complete!")
        print(f"\n   Final Result:")
        print(f"   {json.dumps(processed_result, indent=6)}")
    
    print("\n" + "="*70)
    print("✨ WORKFLOW COMPLETED SUCCESSFULLY")
    print("="*70)


def demo_rejected_workflow():
    """Demo: Workflow that gets rejected"""
    
    print_section("DEMO 2: Workflow with Rejection")
    
    # Upload file
    print("📤 Uploading file...")
    uploaded_file = {
        "filename": "receipt_unclear.jpg",
        "content": "Blurry receipt image with unclear amounts",
        "upload_time": datetime.now().isoformat()
    }
    print(f"   File: {uploaded_file['filename']}")
    
    # Extract (simulated)
    print("\n🤖 Agent extracting data...")
    time.sleep(1)
    
    extracted_data = {
        "document_type": "Receipt",
        "amount": 45.99,  # Uncertain extraction
        "vendor": "Unknown",
        "confidence": 0.45  # Low confidence
    }
    
    print("   ⚠️  Extraction complete (low confidence)")
    print(f"   {json.dumps(extracted_data, indent=6)}")
    
    # Create approval
    print("\n⏸️  PAUSING for human approval...")
    approval_id = approval_store.create_approval_request("demo_002", extracted_data)
    print(f"   Approval ID: {approval_id}")
    
    # Human rejects
    print("\n👤 Human reviewing...")
    simulate_human_approval(approval_id, should_approve=False, delay=2)
    
    # Workflow stops
    print("\n🛑 Workflow TERMINATED due to rejection")
    approval = approval_store.get_approval(approval_id)
    print(f"   Rejection reason: {approval['reviewer_notes']}")
    
    print("\n" + "="*70)
    print("⚠️  WORKFLOW STOPPED - HUMAN INTERVENTION REQUIRED")
    print("="*70)


def demo_dashboard_view():
    """Demo: Show what the dashboard sees"""
    
    print_section("DEMO 3: Dashboard View")
    
    # Create a few approval requests
    print("📋 Creating multiple approval requests...")
    
    approvals_data = [
        {
            "task_id": "task_101",
            "data": {"document": "Contract", "value": 50000}
        },
        {
            "task_id": "task_102",
            "data": {"document": "Invoice", "amount": 1500}
        },
        {
            "task_id": "task_103",
            "data": {"document": "Receipt", "total": 89.99}
        }
    ]
    
    for item in approvals_data:
        approval_id = approval_store.create_approval_request(
            item["task_id"],
            item["data"]
        )
        print(f"   ✓ Created: {approval_id}")
    
    # Show dashboard view
    print("\n📊 Dashboard Display:")
    print_separator("-")
    
    pending = get_pending_approvals()
    print(f"\n🔔 You have {len(pending)} pending approval(s)\n")
    
    for i, approval in enumerate(pending, 1):
        print(f"   [{i}] {approval['id']}")
        print(f"       Task: {approval['task_id']}")
        print(f"       Created: {approval['created_at']}")
        print(f"       Data: {json.dumps(approval['extracted_data'], indent=10)}")
        print()
    
    print_separator("-")
    print("\n✨ Open dashboard.html to approve/reject these requests")
    print("   Dashboard URL: http://localhost:8000/dashboard.html")


def main():
    """Run all demos"""
    
    print("\n")
    print("╔" + "="*68 + "╗")
    print("║" + " "*10 + "Google ADK Agentic System - Human Approval Demo" + " "*10 + "║")
    print("╚" + "="*68 + "╝")
    
    print("\nThis demo shows how the system:")
    print("  1. Extracts data using AI agents")
    print("  2. Pauses and waits for human approval")
    print("  3. Continues or stops based on approval")
    
    input("\nPress Enter to start Demo 1 (Successful Workflow)...")
    demo_successful_workflow()
    
    input("\n\nPress Enter to start Demo 2 (Rejected Workflow)...")
    demo_rejected_workflow()
    
    input("\n\nPress Enter to start Demo 3 (Dashboard View)...")
    demo_dashboard_view()
    
    print("\n\n" + "="*70)
    print("🎉 All demos complete!")
    print("="*70)
    print("\nNext steps:")
    print("  1. Start the API: python approval_api.py")
    print("  2. Open dashboard: http://localhost:8000/dashboard.html")
    print("  3. Review and approve/reject pending requests")
    print("\n")


if __name__ == "__main__":
    main()
