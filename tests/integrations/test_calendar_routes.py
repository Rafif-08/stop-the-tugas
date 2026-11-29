"""Calendar route registration tests."""

import pytest


@pytest.mark.parametrize(
    ("path", "method"),
    [
        ("/api/calendar/month", "GET"),
        ("/api/calendar/day", "GET"),
        ("/api/calendar/agendas", "POST"),
        ("/api/calendar/agendas/1", "DELETE"),
    ],
)
def test_calendar_routes_are_registered_as_placeholders(client, path, method):
    response = client.open(path, method=method)

    assert response.status_code == 501


@pytest.mark.parametrize(
    ("path", "method"),
    [
        ("/api/calendar/month", "POST"),
        ("/api/calendar/day", "POST"),
        ("/api/calendar/agendas", "GET"),
        ("/api/calendar/agendas/1", "GET"),
    ],
)
def test_calendar_routes_reject_unsupported_methods(client, path, method):
    response = client.open(path, method=method)

    assert response.status_code == 405
