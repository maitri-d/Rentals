# Copyright (c) 2026, MTD and contributors
# For license information, please see license.txt

import frappe


def execute(filters=None):
	columns = [{
		"fieldname": "make",
		"label": "Make",
		"fieldtype": "Data"
	}, {
		"fieldname": "total_revenue",
		"label": "Total Revenue",
		"fieldtype": "Currency",
		"options": "INR"
	}, ]
	
	data = frappe.get_all(
		"Ride Booking", 
		fields=["SUM(amount) AS total_revenue", "vehicle.make"], 
		filters={"docstatus": 1}, group_by="make"
	)
	
	chart = {
		"data": {
			"labels": [x.make for x in data],
			"datasets": [{"values": [x.total_revenue for x in data]}],
		},
		"type": "pie"
	}

	return columns, data, "This is the report", chart
