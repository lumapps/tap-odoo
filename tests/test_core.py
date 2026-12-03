"""Tests standard tap features using the built-in SDK tests library."""

import datetime as dt

from singer_sdk.testing import get_tap_test_class

from tap_odoo.tap import TapOdoo

SAMPLE_CONFIG = {
    "start_date": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
    # TODO: Initialize minimal tap config
}


# Run standard built-in tap tests from the SDK:
TestTapOdoo = get_tap_test_class(
    tap_class=TapOdoo,
    config=SAMPLE_CONFIG,
)


# TODO: Create additional tests as appropriate for your tap.
