"""Temporary endpoint target until API handlers are implemented."""

from typing import NoReturn

from flask import abort


def not_implemented(**_kwargs: object) -> NoReturn:
    """Return HTTP 501 for routes whose API handlers are not in scope."""
    abort(501)
