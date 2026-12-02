from inventory.audit import entries, record


def test_audit_starts_empty():
    assert entries() == []


def test_record_movement():
    record("reserve sku-1 5")
    assert "reserve sku-1 5" in entries()
