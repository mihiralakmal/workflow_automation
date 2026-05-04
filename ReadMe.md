# ==========================================================
# API EXAMPLES
# ==========================================================

"""
POST /register
{
 "username":"admin",
 "password":"123456"
}

POST /login
{
 "username":"admin",
 "password":"123456"
}

POST /workflow/submit
{
 "customer":"John Smith",
 "request_type":"Refund",
 "message":"Damaged product need urgent refund"
}

GET /workflow/tasks

GET /reports/summary
"""