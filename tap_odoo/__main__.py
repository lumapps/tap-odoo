"""Odoo entry point."""

from __future__ import annotations

from tap_odoo.tap import TapOdoo

TapOdoo.cli()
