// ERPNext offers Start Reposting only on Queued RIVs; a killed or timed-out run leaves its RIV In Progress.
frappe.ui.form.on("Repost Item Valuation", {
	refresh(frm) {
		if (frm.doc.docstatus === 1 && frm.doc.status === "In Progress") {
			frm.trigger("execute_reposting");
		}
	},
});
