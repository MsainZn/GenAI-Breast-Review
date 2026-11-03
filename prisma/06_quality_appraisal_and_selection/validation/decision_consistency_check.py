#!/usr/bin/env python3
"""Validate the recorded methodological appraisal and qualitative selection.

The review compares studies within clinical-task and model-application groups
using their evaluated contribution, independent validation, relevant comparators,
workflow evidence and informative failures. Those source-linked assessments are
recorded in the CSV ledgers; this script checks their accounting and identities.
It does not score papers, assign decisions, or choose a target number of studies.

Run from any directory with Python 3.9 or later:
    python decision_consistency_check.py
    python decision_consistency_check.py --json
    python decision_consistency_check.py --prisma-dir /path/to/prisma

All inputs are read-only. Results go to standard output; no files are written.
Only the Python standard library is required.
"""

import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import re
import sys
import unicodedata
from urllib.parse import unquote


QUALITY_PASS = {"retain_supported", "retain_exploratory"}
SELECTION_DECISIONS = {"included", "not_selected"}
UPSTREAM_STAGES = {"duplicate_removal", "full_text_screening"}
EXPECTED_COUNTS = {
    "appraised": 484,
    "quality_excluded": 58,
    "quality_passed": 426,
    "not_selected": 217,
    "included": 209,
    "included_database": 202,
    "included_manual": 7,
}


def read_csv(prisma_dir, relative_path, required_columns):
    path = prisma_dir / relative_path
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        missing = set(required_columns) - set(reader.fieldnames or [])
        if missing:
            raise ValueError(f"{relative_path}: missing columns {sorted(missing)}")
        return list(reader)


def index_records(rows, label, key="source_record_id"):
    result = {}
    for row in rows:
        identifier = row[key].strip()
        if not identifier or identifier in result:
            raise ValueError(f"{label}: empty or duplicate {key}: {identifier!r}")
        result[identifier] = row
    return result


def normalize_title(value):
    normalized = unicodedata.normalize("NFKD", value).casefold()
    return "".join(character for character in normalized if character.isalnum())


def normalize_doi(value):
    value = unquote(value.strip()).casefold()
    match = re.search(r"10\.\d{4,9}/[^\s?#]+", value)
    return match.group(0).rstrip(".,;") if match else ""


def validate(prisma_dir):
    checks = []
    errors = []

    def check(condition, description):
        checks.append({"check": description, "passed": bool(condition)})
        if not condition:
            errors.append(description)

    appraisal = read_csv(
        prisma_dir, "06_quality_appraisal_and_selection/quality_appraisal.csv",
        ["source_record_id", "quality_decision", "quality_reason_code", "source_origin"],
    )
    passed = read_csv(
        prisma_dir, "06_quality_appraisal_and_selection/articles_after_quality_appraisal.csv",
        ["source_record_id", "quality_decision", "source_origin"],
    )
    rejected = read_csv(
        prisma_dir, "06_quality_appraisal_and_selection/articles_rejected_by_quality_appraisal.csv",
        ["source_record_id", "quality_decision", "source_origin"],
    )
    ledger = read_csv(
        prisma_dir, "06_quality_appraisal_and_selection/qualitative_selection.csv",
        ["source_record_id", "title", "doi", "source_origin", "selection_decision",
         "reason", "reason_code", "retained_comparators", "current_prisma_stage",
         "current_disposition", "in_current_qualitative_stage"],
    )
    confirmed = read_csv(
        prisma_dir, "09_confirmed_prisma/confirmed_prisma.csv",
        ["title", "path_to_fulltext", "bibtex_to_cite"],
    )
    coding = read_csv(
        prisma_dir, "11_study_coding/study_coding.csv",
        ["key", "primary_subdomain"],
    )
    reconciliation = read_csv(
        prisma_dir, "10_prisma_flow/count_reconciliation.csv",
        ["stage", "database_n", "manual_n", "total_n"],
    )

    app_by_id = index_records(appraisal, "Appraisal ledger")
    pass_by_id = index_records(passed, "Quality-passing records")
    reject_by_id = index_records(rejected, "Quality-excluded records")
    index_records(ledger, "Selection ledger")
    confirmed_by_key = index_records(confirmed, "Confirmed studies", "bibtex_to_cite")
    coding_by_key = index_records(coding, "Study coding", "key")
    flow = index_records(reconciliation, "PRISMA reconciliation", "stage")

    check(all(row["quality_decision"] in QUALITY_PASS | {"exclude_quality"}
              for row in appraisal), "Appraisal decisions use the documented categories")
    expected_pass_ids = {
        key for key, row in app_by_id.items() if row["quality_decision"] in QUALITY_PASS
    }
    expected_reject_ids = {
        key for key, row in app_by_id.items() if row["quality_decision"] == "exclude_quality"
    }
    check(set(pass_by_id) == expected_pass_ids,
          "Quality-passing CSV matches the appraisal ledger by record identifier")
    check(set(reject_by_id) == expected_reject_ids,
          "Quality-excluded CSV matches the appraisal ledger by record identifier")
    check(all(row["quality_decision"] in QUALITY_PASS for row in passed),
          "Every quality-passing record has a passing appraisal decision")
    check(all(row["quality_decision"] == "exclude_quality" for row in rejected),
          "Every quality-excluded record has an exclusion decision")
    check(not (set(pass_by_id) & set(reject_by_id)) and
          set(pass_by_id) | set(reject_by_id) == set(app_by_id),
          "Passing and excluded records partition the appraisal population")

    check(all(row["in_current_qualitative_stage"].casefold() in {"true", "false"}
              for row in ledger), "Selection-stage membership is explicitly recorded")
    active = [row for row in ledger
              if row["in_current_qualitative_stage"].casefold() == "true"]
    upstream = [row for row in ledger
                if row["in_current_qualitative_stage"].casefold() == "false"]
    active_by_id = index_records(active, "Active qualitative selection")
    check(set(active_by_id) == set(pass_by_id),
          "Only quality-passing records enter qualitative selection")
    check(all(row["selection_decision"] in SELECTION_DECISIONS for row in active),
          "Active selection decisions are included or not selected")
    check(all(row["current_prisma_stage"] in UPSTREAM_STAGES for row in upstream),
          "Upstream duplicate and full-text dispositions are outside qualitative selection")
    check(all(row["reason"].strip() for row in active),
          "Every qualitative decision has a recorded contribution-based reason")

    included = [row for row in active if row["selection_decision"] == "included"]
    not_selected = [row for row in active if row["selection_decision"] == "not_selected"]
    included_ids = {row["source_record_id"] for row in included}
    check(all(row["current_prisma_stage"] == "included" and
              row["current_disposition"] == "included" for row in included),
          "Included records have consistent PRISMA dispositions")
    check(all(row["current_prisma_stage"] == "qualitative_selection" and
              row["current_disposition"] == "not_selected" for row in not_selected),
          "Nonselected records have consistent PRISMA dispositions")

    comparator_links = [
        (row["source_record_id"], comparator.strip())
        for row in not_selected
        for comparator in re.split(r"[;,|]", row["retained_comparators"])
        if comparator.strip()
    ]
    check(all(comparator in included_ids for _, comparator in comparator_links),
          "Every recorded retained-comparator link identifies an included study")

    # Publication titles can change between an export and the final article.
    # DOI agreement preserves identity when the wording of a title differs.
    matched_keys = []
    ambiguous_ids = []
    for row in included:
        doi = normalize_doi(row["doi"])
        title = normalize_title(row["title"])
        matches = [candidate["bibtex_to_cite"] for candidate in confirmed
                   if (doi and doi == normalize_doi(candidate["path_to_fulltext"]))
                   or title == normalize_title(candidate["title"])]
        if len(matches) == 1:
            matched_keys.append(matches[0])
        else:
            ambiguous_ids.append(row["source_record_id"])
    check(not ambiguous_ids and len(set(matched_keys)) == len(included) and
          set(matched_keys) == set(confirmed_by_key),
          "Selected records and final extraction are identical by DOI or normalized title")
    check(set(coding_by_key) == set(confirmed_by_key),
          "Study coding and final extraction contain the same citation identifiers")

    origins = Counter(row["source_origin"] for row in included)
    counts = {
        "appraised": len(appraisal),
        "quality_excluded": len(rejected),
        "quality_passed": len(passed),
        "not_selected": len(not_selected),
        "included": len(included),
        "included_database": origins["Database searches"],
        "included_manual": origins["Manual search"],
    }
    for name, expected in EXPECTED_COUNTS.items():
        check(counts[name] == expected, f"Manuscript count agrees: {name} = {expected}")

    stage_rows = {
        "Methodological quality appraised": appraisal,
        "Methodological quality excluded": rejected,
        "Qualitative synthesis assessed": active,
        "Qualitative synthesis not selected": not_selected,
        "Included": included,
    }
    for stage, rows in stage_rows.items():
        if stage not in flow:
            check(False, f"PRISMA reconciliation contains {stage}")
            continue
        stage_origins = Counter(row["source_origin"] for row in rows)
        expected_totals = (stage_origins["Database searches"],
                           stage_origins["Manual search"], len(rows))
        recorded_totals = tuple(int(flow[stage][column])
                                for column in ["database_n", "manual_n", "total_n"])
        check(expected_totals == recorded_totals,
              f"PRISMA total and database/manual components agree: {stage}")

    return {
        "status": "passed" if not errors else "failed",
        "counts": counts,
        "appraisal_categories": dict(sorted(Counter(
            row["quality_reason_code"] for row in rejected).items())),
        "qualitative_exclusion_categories": dict(sorted(Counter(
            row["reason_code"] for row in not_selected).items())),
        "included_appraisal_findings": dict(sorted(Counter(
            app_by_id[row["source_record_id"]]["quality_decision"]
            for row in included if row["source_record_id"] in app_by_id).items())),
        "included_primary_subdomains": dict(sorted(Counter(
            row["primary_subdomain"] for row in coding).items())),
        "upstream_dispositions_in_selection_ledger": len(upstream),
        "retained_comparator_links_checked": len(comparator_links),
        "checks": checks,
        "errors": errors,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--prisma-dir", type=Path,
                        default=Path(__file__).resolve().parents[2],
                        help="PRISMA resource directory (default: this script's repository)")
    parser.add_argument("--json", action="store_true", help="Print the audit as JSON")
    args = parser.parse_args(argv)
    try:
        report = validate(args.prisma_dir.resolve())
    except (OSError, ValueError, KeyError, csv.Error) as error:
        if args.json:
            print(json.dumps({"status": "failed", "errors": [str(error)]}, indent=2))
        else:
            print(f"Validation failed: {error}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        counts = report["counts"]
        print("Recorded appraisal and qualitative-selection audit")
        print(f"Appraised: {counts['appraised']}; quality excluded: "
              f"{counts['quality_excluded']}; quality passed: {counts['quality_passed']}")
        print(f"Qualitative selection: {counts['not_selected']} not selected; "
              f"{counts['included']} included "
              f"({counts['included_database']} database + {counts['included_manual']} manual)")
        print("Qualitative exclusion codes: " + ", ".join(
            f"{code}={count}" for code, count
            in report["qualitative_exclusion_categories"].items()))
        print(f"Checks passed: {sum(item['passed'] for item in report['checks'])}"
              f"/{len(report['checks'])}")
        for error in report["errors"]:
            print(f"FAIL: {error}")
        print(f"Result: {report['status'].upper()}. No files were written.")
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
