"""Reminder route registration tests."""

import pytest


@pytest.mark.parametrize(
    ("path", "method"),
    [
        ("/api/reminders/vapid-public-key", "GET"),
        ("/api/reminders/subscribe", "POST"),
        ("/api/reminders/unsubscribe", "POST"),
        ("/api/reminders/cron/dispatch", "GET"),
    ],
)
def test_reminder_routes_are_registered_as_placeholders(client, path, method):
    response = client.open(path, method=method)

    assert response.status_code == 501


@pytest.mark.parametrize(
    ("path", "method"),
    [
        ("/api/reminders/vapid-public-key", "POST"),
        ("/api/reminders/subscribe", "GET"),
        ("/api/reminders/unsubscribe", "GET"),
        ("/api/reminders/cron/dispatch", "POST"),
    ],
)
def test_reminder_routes_reject_unsupported_methods(client, path, method):
    response = client.open(path, method=method)

    assert response.status_code == 405
