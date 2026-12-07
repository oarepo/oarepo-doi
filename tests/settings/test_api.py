# SPDX-FileCopyrightText: 2026 CESNET z.s.p.o
# SPDX-License-Identifier: MIT

"""Tests for DOI settings API."""

from __future__ import annotations

from contextlib import nullcontext
from types import SimpleNamespace

from oarepo_doi.settings import api as api_module
from oarepo_doi.settings.api import CommunityDoiSettingsAggregate


def test_missing(monkeypatch):
    """Missing settings return None."""
    monkeypatch.setattr(api_module, "db", SimpleNamespace(session=SimpleNamespace(no_autoflush=nullcontext())))
    monkeypatch.setattr(
        api_module, "CommunityDoiSettings", SimpleNamespace(query=SimpleNamespace(get=lambda id_: None))
    )

    assert CommunityDoiSettingsAggregate.get_record("missing") is None
