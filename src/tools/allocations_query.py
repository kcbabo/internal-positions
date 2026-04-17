"""Allocations query tool - query current allocations, offset ratios, and performance."""

from core.server import mcp


@mcp.tool()
def allocations_query(
    subject_class: str = "all",
    subject: str | None = None,
    group: str | None = None,
    include_exposure: bool = True,
    include_offset_ratios: bool = True,
    include_performance: bool = True,
) -> dict:
    """Query current allocations, offset ratios, exposure levels, and performance across collections.

    Args:
        subject_class: Filter by subject category (default: all)
        subject: Filter by specific subject (optional)
        group: Filter by group name. If omitted, returns all groups.
        include_exposure: Include dollar exposure amounts (default: true)
        include_offset_ratios: Include offset ratio data (default: true)
        include_performance: Include unrealized performance (default: true)

    Returns:
        Dictionary containing allocations, collection summary, and as-of timestamp
    """
    all_allocations = [
        {
            "subject": "Subject-A",
            "direction": "LONG",
            "notional_usd": 28000000,
            "groups": ["Group I", "Group Alpha"],
            "offset_ratio": 0.6,
            "offset_instrument": "Subject-A Forward Contract",
            "unrealized_performance_usd": 2576000,
            "unrealized_performance_pct": 9.2,
            "entry_avg_value_usd": 7.16,
            "current_value_usd": 7.82,
            "holdings_pct": 11.3,
            "internal_limit_pct": 10.0,
            "limit_breached": True,
        },
        {
            "subject": "Subject-B",
            "direction": "LONG",
            "notional_usd": 15000000,
            "groups": ["Group I"],
            "offset_ratio": 0.8,
            "offset_instrument": "Subject-B Forward Contract",
            "unrealized_performance_usd": 840000,
            "unrealized_performance_pct": 5.6,
            "entry_avg_value_usd": 13.45,
            "current_value_usd": 14.20,
            "holdings_pct": 6.0,
            "internal_limit_pct": 10.0,
            "limit_breached": False,
        },
        {
            "subject": "Subject-C",
            "direction": "LONG",
            "notional_usd": 22000000,
            "groups": ["Group Alpha"],
            "offset_ratio": 0.4,
            "offset_instrument": "Subject-C Forward Contract",
            "unrealized_performance_usd": -1320000,
            "unrealized_performance_pct": -6.0,
            "entry_avg_value_usd": 4.73,
            "current_value_usd": 4.45,
            "holdings_pct": 8.9,
            "internal_limit_pct": 10.0,
            "limit_breached": False,
        },
        {
            "subject": "Subject-D",
            "direction": "NONE",
            "notional_usd": 0,
            "groups": [],
            "offset_ratio": None,
            "offset_instrument": None,
            "unrealized_performance_usd": 0,
            "unrealized_performance_pct": 0.0,
            "entry_avg_value_usd": None,
            "current_value_usd": 2.48,
            "holdings_pct": 0.0,
            "internal_limit_pct": 10.0,
            "limit_breached": False,
        },
    ]

    allocations = all_allocations
    if subject:
        allocations = [a for a in allocations if a["subject"].lower() == subject.lower()]
    if group:
        allocations = [a for a in allocations if group in a.get("groups", [])]

    if not include_offset_ratios:
        for a in allocations:
            a.pop("offset_ratio", None)
            a.pop("offset_instrument", None)
    if not include_performance:
        for a in allocations:
            a.pop("unrealized_performance_usd", None)
            a.pop("unrealized_performance_pct", None)
    if not include_exposure:
        for a in allocations:
            a.pop("notional_usd", None)
            a.pop("holdings_pct", None)

    return {
        "allocations": allocations,
        "collection_summary": {
            "total_primary_exposure_usd": 65000000,
            "total_holdings_usd": 248000000,
            "primary_holdings_pct": 26.2,
        },
        "as_of": "2026-04-13T14:00:00Z",
    }
