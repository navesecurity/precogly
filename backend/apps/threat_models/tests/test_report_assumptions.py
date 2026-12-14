from django.test import SimpleTestCase

from apps.threat_models.report_service import normalize_assumptions


class NormalizeAssumptionsTests(SimpleTestCase):
    def test_well_formed_entry_is_unchanged(self):
        entry = {"id": "a1", "description": "d", "validity": "confirmed", "topics": ["x"]}
        self.assertEqual(normalize_assumptions([entry]), [entry])

    def test_bare_string_becomes_unconfirmed_entry(self):
        out = normalize_assumptions(["plain text"])
        self.assertEqual(out, [{"id": "a1", "description": "plain text", "validity": "unconfirmed", "topics": []}])

    def test_missing_and_invalid_fields_are_filled(self):
        out = normalize_assumptions([{"description": "d", "validity": "maybe", "topics": "net"}])
        self.assertEqual(out[0]["validity"], "unconfirmed")
        self.assertEqual(out[0]["topics"], [])
        self.assertEqual(out[0]["id"], "a1")

    def test_nothing_is_dropped_and_none_is_empty(self):
        self.assertEqual(len(normalize_assumptions(["a", {"description": "b"}, 7])), 3)
        self.assertEqual(normalize_assumptions(None), [])
