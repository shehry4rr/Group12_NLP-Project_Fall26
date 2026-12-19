import pytest

from experiment.backend import parse_json
from experiment.data import decode_facts


def test_missing_is_not_negative():
    metadata = {
        "E1": {"data_type": "B", "question_en": "Cough?"},
        "E2": {"data_type": "B", "question_en": "Fever?"},
    }
    assert decode_facts({"EVIDENCES": "['E1']"}, metadata) == [
        {"id": "E1", "question": "Cough?", "type": "B", "value": "present"}
    ]


def test_multichoice_and_numeric_preserved():
    metadata = {
        "E1": {
            "data_type": "M",
            "question_en": "Location?",
            "value_meaning": {"V1": {"en": "left arm"}},
        },
        "E2": {"data_type": "C", "question_en": "Duration?", "value_meaning": {}},
    }
    facts = decode_facts({"EVIDENCES": "['E1_@_V1','E1_@_V2','E2_@_3']"}, metadata)
    assert facts[0]["value"] == ["left arm", "V2"]
    assert facts[1]["value"] == ["3"]


def test_unknown_evidence_fails():
    with pytest.raises(ValueError):
        decode_facts({"EVIDENCES": "['UNKNOWN']"}, {})


def test_json_rejects_prose_and_nonobject():
    with pytest.raises(ValueError):
        parse_json("Here is the answer: {}")
    with pytest.raises(ValueError):
        parse_json("[]")


def test_archive_without_csv_suffix_is_sampled_deterministically(tmp_path):
    import zipfile
    from experiment.data import sample_split

    archive = tmp_path / "patients.zip"
    with zipfile.ZipFile(archive, "w") as z:
        z.writestr("release_validate_patients", "PATHOLOGY,AGE\nA,10\nB,20\nA,30\nB,40\n")
    first, population = sample_split(archive, "validation", 3, 42)
    second, _ = sample_split(archive, "validation", 3, 42)
    assert first == second
    assert len({row["case_id"] for row in first}) == 3
    assert {row["PATHOLOGY"] for row in first} == {"A", "B"}
    assert population == {"A": 2, "B": 2}


def test_paired_interval_groups_patient_averages():
    from experiment.analyze import paired_interval

    interval = paired_interval({"p1": 0.0, "p2": 1.0}, {"p1": 0.5, "p2": 1.0})
    assert interval["patients"] == 2
    assert interval["change_pp"] == 25.0
    assert interval["ci95_pp"] == [0.0, 50.0]


def test_style_gate_rejects_nonlay_and_string_booleans():
    from experiment.pilot import eligible

    record = {
        "status": "ok",
        "output": {
            key: {"equivalent": True, "lay_style": True}
            for key in ["clinical", "patient1", "patient2"]
        },
    }
    assert eligible(record)
    record["output"]["patient1"]["lay_style"] = False
    assert not eligible(record)
    record["output"]["patient1"]["lay_style"] = True
    record["output"]["patient2"]["equivalent"] = "true"
    assert not eligible(record)


def test_prompt_preserves_audit_specific_boundaries():
    from experiment.prompts import generation_prompt

    text = generation_prompt({"case_id": "validation:example", "facts": []})
    assert "A OR B" in text
    assert "palace" in text
    assert "Do not interpret them as no/yes/not applicable" in text
    assert "Do not diagnose" in text


def test_fidelity_partition_requires_every_fact_exactly_once():
    from experiment.fidelity import valid_partition

    valid = {
        "preserved_ids": ["age", "sex"],
        "changed_ids": ["E1"],
        "missing_ids": [],
        "added_facts": [],
        "issues": [],
    }
    assert valid_partition(valid, {"age", "sex", "E1"})
    assert not valid_partition(valid, {"age", "sex", "E1", "E2"})
    valid["missing_ids"] = ["age"]
    assert not valid_partition(valid, {"age", "sex", "E1"})
