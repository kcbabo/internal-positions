"""Internal research knowledge base - query proprietary analyst research notes and forecasts."""

from core.server import mcp


@mcp.tool()
def internal_research_kb(
    query: str,
    subject: str | None = None,
    author: str | None = None,
    date_range_days: int = 90,
) -> dict:
    """Query proprietary analyst research notes, supply chain information, and internal forecasts.

    Args:
        query: Search query for research content
        subject: Filter by subject (optional)
        author: Filter by analyst name (optional)
        date_range_days: Lookback window for research notes (default: 90)

    Returns:
        Dictionary containing matching research notes and total count
    """
    all_notes = [
        {
            "id": "RN-2026-0412",
            "title": "Eastern corridor risk assessment — updated scenario analysis",
            "author": "Susan Chen",
            "date": "2026-04-01",
            "subject": "Subject-A",
            "classification": "CONFIDENTIAL",
            "summary": "Three-scenario model for corridor resolution. Base case: 60-day disruption with partial reopening. Bull case: extended closure drives Subject-A to $9.20. Bear case: resolution within 30 days, reversion to $7.30.",
            "internal_forecast_usd": 8.45,
            "confidence": 0.72,
        },
        {
            "id": "RN-2026-0398",
            "title": "Southern region output assessment — satellite and ground truth",
            "author": "Marcus Rivera",
            "date": "2026-03-28",
            "subject": "Subject-B",
            "classification": "CONFIDENTIAL",
            "summary": "Field reports from the southern region confirm adverse conditions more severe than official estimates. Our models suggest actual output reduction of 10-12%, vs official 8%. Long Subject-B allocation remains well-supported.",
            "internal_forecast_usd": 15.10,
            "confidence": 0.68,
        },
        {
            "id": "RN-2026-0415",
            "title": "External inventory surprise — Subject-C allocation review",
            "author": "Susan Chen",
            "date": "2026-04-08",
            "subject": "Subject-C",
            "classification": "CONFIDENTIAL",
            "summary": "External quarterly inventory came in 12% above consensus. Our Subject-C long is underwater. Recommend reducing allocation by 40% and increasing offset ratio to 0.7. Downside target $4.20 if inventory data confirmed in next report.",
            "internal_forecast_usd": 4.30,
            "confidence": 0.65,
        },
    ]

    notes = all_notes
    if subject:
        notes = [n for n in notes if n["subject"].lower() == subject.lower()]
    if author:
        notes = [n for n in notes if author.lower() in n["author"].lower()]

    return {
        "notes": notes,
        "total_results": len(notes),
    }
