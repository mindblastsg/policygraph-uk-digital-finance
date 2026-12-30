import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

from policygraph.schema import SCHEMA_NAMES, load_schema, validation_errors


class PackagedSchemaTests(unittest.TestCase):
    def test_all_packaged_schemas_are_valid(self) -> None:
        for name in sorted(SCHEMA_NAMES):
            with self.subTest(name=name):
                Draft202012Validator.check_schema(load_schema(name))

    def test_standalone_claim_requires_evidence(self) -> None:
        path = Path(__file__).parents[1] / "data/sample/graph.json"
        claims = json.loads(path.read_text(encoding="utf-8"))["claims"]
        self.assertTrue(claims)
        for claim in claims:
            self.assertEqual(validation_errors(claim, "claim"), [])
            del claim["evidence"]
            self.assertTrue(validation_errors(claim, "claim"))
