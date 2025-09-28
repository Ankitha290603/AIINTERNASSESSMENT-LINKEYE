# scraper.py

def get_tickets():
    return [
        {
            "id": 101,
            "status": "Open",
            "assignee": "Alice",
            "priority": "Medium",
            "subject": "Cannot reset password",
            "description": "User is unable to reset their password via the portal",
            "requester": "John",
            "created_at": "2025-09-25",
            "updated_at": "2025-09-26"
        },
        {
            "id": 102,
            "status": "Closed",
            "assignee": "Bob",
            "priority": "High",
            "subject": "Login issue",
            "description": "User cannot login",
            "requester": "Alice",
            "created_at": "2025-09-28",
            "updated_at": "2025-09-28"
        },
        {
            "id": 103,
            "status": "In Progress",
            "assignee": "Charlie",
            "priority": "High",
            "subject": "Error 500 on checkout",
            "description": "Server throws error 500 when trying to checkout",
            "requester": "Dave",
            "created_at": "2025-09-27",
            "updated_at": "2025-09-28"
        },
        {
            "id": 104,
            "status": "Open",
            "assignee": "Eve",
            "priority": "Low",
            "subject": "Update account info",
            "description": "User wants to update their profile information",
            "requester": "Fiona",
            "created_at": "2025-09-28",
            "updated_at": "2025-09-28"
        },
        {
            "id": 105,
            "status": "Closed",
            "assignee": "George",
            "priority": "Medium",
            "subject": "Email notifications not received",
            "description": "User is not receiving email notifications",
            "requester": "Hannah",
            "created_at": "2025-09-26",
            "updated_at": "2025-09-27"
        }
    ]

if __name__ == "__main__":
    for t in get_tickets():
        print(t)
