"""Odoo tap class."""

from __future__ import annotations

import sys

from singer_sdk import Tap
from singer_sdk import typing as th  # JSON schema typing helpers

# TODO: Import your custom stream types here:
from tap_odoo import streams

if sys.version_info >= (3, 12):
    from typing import override
else:
    from typing_extensions import override


class TapOdoo(Tap):
    """Singer tap for Odoo."""

    name = "tap-odoo"

    # TODO: Update this section with the actual config values you expect:
    config_jsonschema = th.PropertiesList(
        th.Property(
            "auth_token",
            th.StringType(nullable=False),
            required=True,
            secret=True,  # Flag config as protected.
            title="Auth Token",
            description="The token to authenticate against Odoo",
        ),
        th.Property(
            "api_url",
            th.StringType(nullable=False),
            title="API URL",
            default="https://api.mysample.com",
            description="The url for the API service",
        ),
    ).to_dict()

    @override
    def discover_streams(self) -> list[streams.OdooStream]:
        """Return a list of discovered streams.

        Returns:
            A list of discovered streams.
        """
        return [
            streams.AccountTagsStream(self),
            streams.AccountsStream(self),
            streams.AnalyticAccountsStream(self),
            streams.AnalyticLinesStream(self),
            streams.AnalyticPlansStream(self),
            streams.CompaniesStream(self),
            streams.CurrencyRatesStream(self),
            streams.FiscalRatesStream(self),
            streams.CountriesStream(self),
            streams.StatesStream(self),
            streams.CountryGroupsStream(self),
            streams.PartnersStream(self),
            streams.PartnerCategoriesStream(self),
            streams.PartnerIndustriesStream(self),
            streams.AccountMovesStream(self),
            streams.AccountMoveLinesStream(self),
            streams.AccountJournalsStream(self),
            streams.CurrenciesStream(self),
        ]

if __name__ == "__main__":
    TapOdoo.cli()
