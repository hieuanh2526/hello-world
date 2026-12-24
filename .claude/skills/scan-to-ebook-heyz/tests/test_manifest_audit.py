from scripts.manifest_integrity_audit import audit_manifest, is_pass


def test_manifest_detects_sequence_and_asset_errors():
    data = {
        "source_assets": [{"asset_id":"SRC1"}],
        "expected_sequence_count": 3,
        "pages": [
            {"source_page_id":"P1","sequence_index":1,"physical_pdf_page":1,"source_asset_id":"SRC1","status":"INGESTED"},
            {"source_page_id":"P1","sequence_index":3,"physical_pdf_page":1,"source_asset_id":"MISSING","status":"REVIEW"},
        ],
    }
    r = audit_manifest(data)
    assert r["duplicate_source_page_ids"] == ["P1"]
    assert r["duplicate_physical_pdf_pages"] == [1]
    assert r["missing_sequence_indexes"] == [2]
    assert r["unknown_source_asset_refs"] == ["MISSING"]
    assert not is_pass(r)
