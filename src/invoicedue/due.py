"""Invoice due dates and overdue checks."""
import datetime as dt

TERMS = {"NET15": 15, "NET30": 30, "NET60": 60}


def due_date(issued, terms):
    """Date the invoice must be paid by."""
    if terms not in TERMS:
        raise ValueError(f"unknown payment terms {terms!r}")
    return issued + dt.timedelta(days=TERMS[terms])


def days_overdue(issued, terms, today=None):
    """Days past the due date (0 if not overdue). Today is taken in UTC."""
    if today is None:
        today = dt.datetime.now(dt.timezone.utc).date()
    return max(0, (today - due_date(issued, terms)).days)


def is_overdue(issued, terms, today=None):
    return days_overdue(issued, terms, today) > 0
