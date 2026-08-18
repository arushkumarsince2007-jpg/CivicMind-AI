"""
tracking_agent.py — was an empty file before, despite the README
listing "Tracking Agent" as one of six working agents. This is the
real, minimal implementation: it logs every status transition a
complaint goes through, so there's an actual audit trail backing up
the "complaint lifecycle tracking" claim.
"""

from datetime import datetime, timezone


def log_status_change(complaint_id: int, old_status: str, new_status: str):
    """
    Minimal append-only audit log. Prints to stdout (visible in server
    logs / Render-Railway-Fly log viewers) — swap this for a real
    `status_history` DB table if you want queryable history later.
    """
    timestamp = datetime.now(timezone.utc).isoformat()
    print(f"[tracking_agent] {timestamp} — complaint #{complaint_id}: "
          f"'{old_status}' -> '{new_status}'")


def track_new_complaint(complaint_id: int, status: str):
    log_status_change(complaint_id, old_status="(none)", new_status=status)
