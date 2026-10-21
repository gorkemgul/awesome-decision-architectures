import copy
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import catalog  # noqa: E402

BASE = {
    "id": "demo", "name": "Demo", "category": "encoder", "inputs": ["T"], "outputs": ["noul", "choice"],
    "interaction": "custom", "architecture": "Encoder with a per-option mask readout", "notes": "Fixture.",
    "variants": [], "source_date": None, "source_date_kind": None,
    "sources": [{"kind": "model-card", "title": "Demo card", "url": "https://huggingface.co/demo/demo", "reviewed_on": "2026-10-21", "review_level": "model-card"}],
}


def make(**changes):
    model = copy.deepcopy(BASE)
    model.update(changes)
    return {"schema_version": 1, "as_of": "2026-10-21", "models": [model]}


class SchemaTest(unittest.TestCase):
    def test_categories(self):
        self.assertEqual(list(catalog.CATEGORIES), ["precursors", "decoder-head", "lm-logit", "encoder", "compact", "api"])

    def test_valid_record(self):
        catalog.validate(make())
        catalog.validate(make(inputs=["T", "I", "A", "V"], outputs=["noul", "choice", "score"], interaction="systemone"))

    def test_text_state_required(self):
        with self.assertRaises(ValueError):
            catalog.validate(make(inputs=["I"]))

    def test_unknown_input_code(self):
        with self.assertRaises(ValueError):
            catalog.validate(make(inputs=["T", "S"]))

    def test_outputs_are_question_types(self):
        for bad in ([], ["I"], ["noul", "noul"], ["yes-no"]):
            with self.assertRaises(ValueError, msg=bad):
                catalog.validate(make(outputs=bad))

    def test_interaction_values(self):
        with self.assertRaises(ValueError):
            catalog.validate(make(interaction="generation"))

    def test_ledger_path(self):
        self.assertEqual(catalog.DAILY.name, "decision-arxiv-daily.json")


if __name__ == "__main__":
    unittest.main()
