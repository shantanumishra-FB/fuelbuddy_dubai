import frappe

REPOST_ENTRIES = "erpnext.stock.doctype.repost_item_valuation.repost_item_valuation.repost_entries"


@frappe.whitelist(methods=["POST"])
def execute_repost_item_valuation():
    frappe.has_permission("Repost Item Valuation", "write", throw=True)
    job = frappe.enqueue(
        REPOST_ENTRIES,
        queue="long",
        timeout=48 * 60 * 60,
        # Same job ID as ERPNext's scheduled repost, so only one of the two can be queued or running.
        job_id=f"scheduled_job::{REPOST_ENTRIES}",
        deduplicate=True,
    )
    if not job:
        frappe.throw("Reposting is already queued or running.")
