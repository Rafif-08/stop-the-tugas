"""Materials route registration tests."""

import pytest


@pytest.mark.parametrize(
    ("path", "method"),
    [
        ("/api/materials", "GET"),
        ("/api/materials", "POST"),
        ("/api/materials/1/file", "GET"),
        ("/api/materials/1", "DELETE"),
    ],
)
def test_material_routes_are_registered_as_placeholders(client, path, method):
    response = client.open(path, method=method)

    assert response.status_code == 501


@pytest.mark.parametrize(
    ("path", "method"),
    [
        ("/api/materials", "DELETE"),
        ("/api/materials/1/file", "POST"),
        ("/api/materials/1", "GET"),
    ],
)
def test_material_routes_reject_unsupported_methods(client, path, method):
    response = client.open(path, method=method)

    assert response.status_code == 405
