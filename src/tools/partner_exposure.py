"""Partner exposure tool - query aggregated partner exposure across operating groups."""

from core.server import mcp


@mcp.tool()
def partner_exposure(
    partner: str | None = None,
    subject: str | None = None,
    top_n: int = 10,
    threshold_usd: float | None = None,
) -> dict:
    """Query aggregated partner exposure across operating groups and collections.

    Args:
        partner: Filter by specific partner name (optional). If omitted, returns top exposures.
        subject: Filter by subject (optional)
        top_n: Number of top partners to return (default: 10)
        threshold_usd: Only return partners above this exposure threshold (optional)

    Returns:
        Dictionary containing partner exposures and total exposure
    """
    all_partners = [
        {
            "partner_name": "Meridian Operations AG",
            "entity_id": "ENT-01547",
            "total_exposure_usd": 12400000,
            "subjects": ["Subject-A", "Subject-C"],
            "jurisdiction": "CH",
            "credit_rating": "A-",
            "last_review_date": "2026-02-15",
            "risk_flag": False,
        },
        {
            "partner_name": "Pacific Basin Supply Ltd",
            "entity_id": "ENT-01623",
            "total_exposure_usd": 9800000,
            "subjects": ["Subject-B", "Subject-C"],
            "jurisdiction": "SG",
            "credit_rating": "BBB+",
            "last_review_date": "2026-01-20",
            "risk_flag": False,
        },
        {
            "partner_name": "Atlas Supply Partners SA",
            "entity_id": "ENT-01701",
            "total_exposure_usd": 8200000,
            "subjects": ["Subject-A", "Subject-B"],
            "jurisdiction": "CH",
            "credit_rating": "A",
            "last_review_date": "2026-03-01",
            "risk_flag": False,
        },
        {
            "partner_name": "Heartland Forwards LLC",
            "entity_id": "ENT-01445",
            "total_exposure_usd": 6500000,
            "subjects": ["Subject-C", "Subject-A"],
            "jurisdiction": "US",
            "credit_rating": "BBB",
            "last_review_date": "2026-02-28",
            "risk_flag": False,
        },
    ]

    results = all_partners
    if partner:
        results = [p for p in results if partner.lower() in p["partner_name"].lower()]
    if subject:
        results = [p for p in results if subject in p["subjects"]]
    if threshold_usd:
        results = [p for p in results if p["total_exposure_usd"] >= threshold_usd]

    results = results[:top_n]

    return {
        "partners": results,
        "total_partner_exposure_usd": 87000000,
        "as_of": "2026-04-13T14:00:00Z",
    }
