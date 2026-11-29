
DOCUMENTS = [
    {
        "id": "HR-001",
        "title": "Annual Leave Policy",
        "department": "HR",
        "content": (
            "Employees receive 18 annual leaves "
            "per calendar year. Leave requests must "
            "be submitted through the HR portal."
        ),
    },
    {
        "id": "HR-002",
        "title": "Sick Leave Policy",
        "department": "HR",
        "content": (
            "Employees receive 8 sick leaves per year. "
            "A medical certificate is required for "
            "more than 3 consecutive sick leave days."
        ),
    },
    {
        "id": "IT-001",
        "title": "Password Security Policy",
        "department": "IT",
        "content": (
            "Employee passwords must contain at least "
            "12 characters. Password reset requests "
            "must be submitted to the IT helpdesk."
        ),
    },
    {
        "id": "FIN-001",
        "title": "Travel Reimbursement Policy",
        "department": "Finance",
        "content": (
            "Travel reimbursement requests must be "
            "submitted within 30 days of completing "
            "the business trip."
        ),
    },
    {
        "id": "HR-003",
        "title": "Notice Period Policy",
        "department": "HR",
        "content": (
            "Employees must serve a notice period "
            "of 60 days unless an alternative "
            "arrangement is approved by management."
        ),
    },
]

def get_documents() -> list[dict]:

    return DOCUMENTS