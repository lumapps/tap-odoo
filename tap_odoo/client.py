"""REST client handling, including OdooStream base class."""

from __future__ import annotations
import logging

import sys
from typing import TYPE_CHECKING, Any

from singer_sdk import SchemaDirectory, StreamSchema
from singer_sdk.authenticators import BearerTokenAuthenticator
from singer_sdk.streams import RESTStream

from tap_odoo import schemas

if sys.version_info >= (3, 12):
    from typing import override
else:
    from typing_extensions import override

from singer_sdk.helpers.types import Context
from singer_sdk.pagination import BaseAPIPaginator, OffsetPaginator
from singer_sdk.streams.rest import _TToken, HTTPRequest, JSONPayload, PageContext


# TODO: Delete this is if not using json files for schema definition
SCHEMAS_DIR = SchemaDirectory(schemas)


class OdooStream(RESTStream):
    """Odoo stream class."""

    # JSONPath expression that selects the records in the API response. "$[*]"
    # matches every item of a top-level array. If the records are wrapped in an
    # envelope, like `{"data": [{"id": 1}, {"id": 2}]}`, use "$.data[*]" instead. If
    # the response is a single object, use "$". Update this value if necessary or
    # override `parse_response`.
    records_jsonpath = "$[*]"

    # Update this value if necessary or override `get_new_paginator`.
    next_page_token_jsonpath = "$.next_page"  # ruff:ignore[hardcoded-password-string]

    page_size = 1000
    order = None
    schema = StreamSchema(SCHEMAS_DIR)

    @override
    @property
    def url_base(self) -> str:
        """The API URL root, configurable via tap settings."""
        # TODO: hardcode a value here, or retrieve it from self.config
        return self.config["api_url"]

    @override
    @property
    def authenticator(self) -> BearerTokenAuthenticator:
        """An authenticator object."""
        return BearerTokenAuthenticator(token=self.config["auth_token"])

    @property
    @override
    def http_headers(self) -> dict:
        """A dictionary of HTTP headers."""
        # If not using an authenticator, you may also provide inline auth headers:
        # headers["Private-Token"] = self.config.get("auth_token")
        return {}

    @override
    def get_new_paginator(self) -> BaseAPIPaginator | None:
        """Create a new pagination helper instance.

        If the source API can make use of the `next_page_token_jsonpath`
        attribute, or it contains a `X-Next-Page` header in the response
        then you can remove this method.

        If you need custom pagination that uses page numbers, "next" links, or
        other approaches, please read the guide: https://sdk.meltano.com/en/v0.25.0/guides/pagination-classes.html.

        Returns:
            A pagination helper instance, or ``None`` to indicate pagination
            is not supported.
        """
        return OffsetPaginator(start_value=0, page_size=self.page_size)

    @override
    def prepare_request_payload(
        self,
        context: Context | None,
        next_page_token: _TToken | None,
    ) -> JSONPayload:

        data = {}
        if (self.replication_key):
            starting_replication_key_value = self.get_starting_replication_key_value(context)
            if (starting_replication_key_value is not None):
                data["domain"] = [[self.replication_key, ">", starting_replication_key_value]]

        data["offset"] = next_page_token
        data["limit"] = self.page_size
        data["fields"] = list(self.schema["properties"].keys())
        data["order"] = self.order
        return data

    @override
    def get_http_request(self, *, page: PageContext[Any]) -> HTTPRequest:
        """Return a request object for this stream.

        Args:
            offset: An object containing the stream partition or context dictionary,
                and the next page token if applicable.

        Returns:
            An HTTP request for this stream.
        """
        request = super().get_http_request(page=page)
        request.method = "POST"
        logging.info(request.data)
        return request

    @override
    def post_process(
        self,
        row: dict,
        context: Context | None = None,
    ) -> dict | None:
        """As needed, append or transform raw data to match expected structure.

        Note: As of SDK v0.47.0, this method is automatically executed for all stream types.
        You should not need to call this method directly in custom `get_records` implementations.

        Args:
            row: An individual record from the stream.
            context: The stream context.

        Returns:
            The updated record dictionary, or ``None`` to skip the record.
        """
        # TODO: Delete this method if not needed.
        return row
