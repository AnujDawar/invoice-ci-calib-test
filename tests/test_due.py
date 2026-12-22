import datetime as dt

import pytest

from invoicedue import days_overdue, due_date, is_overdue

ISSUED = dt.date(2026, 11, 2)


def test_due_date_net30():
    assert due_date(ISSUED, "NET30") == dt.date(2026, 12, 2)


def test_unknown_terms_rejected():
    with pytest.raises(ValueError):
        due_date(ISSUED, "NET99")


def test_days_overdue_fixed_today():
    assert days_overdue(ISSUED, "NET15", today=dt.date(2026, 11, 20)) == 3


def test_not_overdue_on_due_date():
    assert not is_overdue(ISSUED, "NET30", today=dt.date(2026, 12, 2))


def test_new_invoice_not_overdue_now():
    assert not is_overdue(dt.date.today(), "NET30")
