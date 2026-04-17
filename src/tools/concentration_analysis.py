"""Concentration analysis tool - analyze collection concentration by various dimensions."""

from core.server import mcp


@mcp.tool()
def concentration_analysis(
    dimension: str,
    group: str | None = None,
    threshold_pct: float = 10.0,
) -> dict:
    """Analyze collection concentration by subject, region, and delivery window.

    Args:
        dimension: Concentration dimension: SUBJECT, REGION, DELIVERY_WINDOW, PARTNER
        group: Filter by group. If omitted, analyzes all groups.
        threshold_pct: Flag allocations exceeding this percentage of total holdings (default: 10.0)

    Returns:
        Dictionary containing concentration analysis and breach count
    """
    concentrations_by_dimension = {
        "SUBJECT": [
            {
                "dimension": "SUBJECT",
                "name": "Subject-A",
                "exposure_usd": 28000000,
                "holdings_pct": 11.3,
                "threshold_pct": threshold_pct,
                "breached": 11.3 > threshold_pct,
                "recommendation": "Reduce allocation or seek committee approval for limit exception" if 11.3 > threshold_pct else "Within limits",
            },
            {
                "dimension": "SUBJECT",
                "name": "Subject-C",
                "exposure_usd": 22000000,
                "holdings_pct": 8.9,
                "threshold_pct": threshold_pct,
                "breached": 8.9 > threshold_pct,
                "recommendation": "Within limits" if 8.9 <= threshold_pct else "Review required",
            },
            {
                "dimension": "SUBJECT",
                "name": "Subject-B",
                "exposure_usd": 15000000,
                "holdings_pct": 6.0,
                "threshold_pct": threshold_pct,
                "breached": 6.0 > threshold_pct,
                "recommendation": "Within limits",
            },
        ],
        "REGION": [
            {
                "dimension": "REGION",
                "name": "North America",
                "exposure_usd": 45000000,
                "holdings_pct": 18.1,
                "threshold_pct": 25.0,
                "breached": False,
                "recommendation": "Within limits",
            },
            {
                "dimension": "REGION",
                "name": "Eastern",
                "exposure_usd": 12000000,
                "holdings_pct": 4.8,
                "threshold_pct": 15.0,
                "breached": False,
                "recommendation": "Within limits but monitor given corridor disruption",
            },
        ],
        "PARTNER": [
            {
                "dimension": "PARTNER",
                "name": "Meridian Operations AG",
                "exposure_usd": 12400000,
                "holdings_pct": 5.0,
                "threshold_pct": threshold_pct,
                "breached": False,
                "recommendation": "Within limits",
            },
        ],
    }

    concentrations = concentrations_by_dimension.get(dimension, [])
    total_breaches = sum(1 for c in concentrations if c["breached"])

    return {
        "concentrations": concentrations,
        "total_breaches": total_breaches,
        "as_of": "2026-04-13T14:00:00Z",
    }
