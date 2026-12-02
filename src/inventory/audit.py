"""Audit trail of stock movements, kept in memory."""

AUDIT_LOG: list[str] = []


def record(event: str) -> None:
    AUDIT_LOG.append(event)


def entries() -> list[str]:
    return list(AUDIT_LOG)
