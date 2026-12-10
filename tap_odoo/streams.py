"""Stream type classes for tap-odoo."""

from __future__ import annotations
from typing import ClassVar

from singer_sdk import typing as th, SchemaDirectory, StreamSchema  # JSON Schema typing helpers

from tap_odoo.client import OdooStream
from tap_odoo import schemas
SCHEMAS_DIR = SchemaDirectory(schemas)

class AccountsStream(OdooStream):
    """Define custom stream."""

    name = "accounts"
    path = "/json/2/account.account/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)
    
class AccountMovesStream(OdooStream):
    """Define custom stream."""

    name = "account_moves"
    path = "/json/2/account.move/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class AccountMoveLinesStream(OdooStream):
    """Define custom stream."""

    name = "account_move_lines"
    path = "/json/2/account.move.line/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class AccountJournalsStream(OdooStream):
    """Define custom stream."""

    name = "account_journals"
    path = "/json/2/account.journal/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class CompaniesStream(OdooStream):
    """Define custom stream."""

    name = "companies"
    path = "/json/2/res.company/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class AnalyticPlansStream(OdooStream):
    """Define custom stream."""

    name = "analytic_plans"
    path = "/json/2/account.analytic.plan/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class AnalyticLinesStream(OdooStream):
    """Define custom stream."""

    name = "analytic_lines"
    path = "/json/2/account.analytic.line/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class AnalyticAccountsStream(OdooStream):
    """Define custom stream."""

    name = "analytic_accounts"
    path = "/json/2/account.analytic.account/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class FiscalRatesStream(OdooStream):
    """Define custom stream."""

    name = "fiscal_rates"
    path = "/json/2/account.account.fiscal.rate/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class CurrenciesStream(OdooStream):
    """Define custom stream."""

    name = "currencies"
    path = "/json/2/res.currency/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class CurrencyRatesStream(OdooStream):
    """Define custom stream."""

    name = "currency_rates"
    path = "/json/2/res.currency.rate/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class AccountTagsStream(OdooStream):
    """Define custom stream."""

    name = "account_tags"
    path = "/json/2/account.account.tag/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class CountriesStream(OdooStream):
    """Define custom stream."""

    name = "countries"
    path = "/json/2/res.country/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class StatesStream(OdooStream):
    """Define custom stream."""

    name = "states"
    path = "/json/2/res.country.state/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class CountryGroupsStream(OdooStream):
    """Define custom stream."""

    name = "country_groups"
    path = "/json/2/res.country.group/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class PartnersStream(OdooStream):
    """Define custom stream."""

    name = "partners"
    path = "/json/2/res.partner/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class PartnerCategoriesStream(OdooStream):
    """Define custom stream."""

    name = "partner_categories"
    path = "/json/2/res.partner.category/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)

class PartnerIndustriesStream(OdooStream):
    """Define custom stream."""

    name = "partner_industries"
    path = "/json/2/res.partner.industry/search_read"
    primary_keys = ("id",)
    replication_key = "write_date"
    order = "write_date asc, id"
    schema: ClassVar[StreamSchema] = StreamSchema(SCHEMAS_DIR)
