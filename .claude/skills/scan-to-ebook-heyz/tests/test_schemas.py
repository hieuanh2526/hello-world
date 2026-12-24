import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]


def validate(schema_name, instance_name):
    schema = json.loads((ROOT / "schemas" / schema_name).read_text(encoding="utf-8"))
    inst = json.loads((ROOT / instance_name).read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema).validate(inst)


def test_source_manifest_portable_schema():
    validate("source_manifest.schema.json", "templates/source_manifest.json")


def test_semantic_model_schema():
    validate("semantic_page_model.schema.json", "examples/semantic_page_model_067.json")


def test_page_record_schema():
    validate("page_record.schema.json", "examples/page_record_067.json")


def test_interaction_schema():
    validate("interaction_map.schema.json", "templates/heyzine_interaction_map.json")


def test_nonempty_source_manifest_exercises_bundled_defs():
    schema = json.loads((ROOT / "schemas/source_manifest.schema.json").read_text(encoding="utf-8"))
    page = json.loads((ROOT / "examples/page_record_067.json").read_text(encoding="utf-8"))
    inst = {
        "document_id":"DOC", "manifest_version":"1.1", "source_type":"scan_pdf",
        "source_assets":[{"asset_id":"SRC001","path":"scan.pdf","mime_type":"application/pdf","sha256":None,"role":"PRIMARY","authority_rank":1,"notes":[]}],
        "pages":[page], "expected_sequence_count":67, "notes":[]
    }
    Draft202012Validator(schema).validate(inst)


def test_release_manifest_schema():
    validate("release_manifest.schema.json", "templates/release_manifest.json")
