"""Findings ledger for the extinction pilot.

    python3 research/extinction-pilot/ledger/ledger.py check
    python3 research/extinction-pilot/ledger/ledger.py digest

Standard library only.
"""
import json
import sys
from collections import Counter, OrderedDict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
RECORDS = HERE / "records.jsonl"
SOURCES = HERE / "sources_read.jsonl"
UNREAD = HERE / "unread_works.json"
DIGEST = HERE / "digest.md"

CATEGORIES = ["extinct_species", "extinction_cause", "context"]
VERDICTS = ["known", "partly_known", "not_found_in_literature_read"]
WITNESS = ["first_hand", "relayed", "retrospective", "unknown"]
PRECISION = ["day", "month", "year", "range", "unknown"]

REQUIRED = {
    "": ["id", "source", "statement", "taxon_as_written", "relevance", "quantity", "action", "witness",
         "reading", "literature", "write_up", "notes"],
    "source": ["archive", "inventory", "scans", "folio", "document", "author", "document_date",
               "original_or_copy", "viewer_url"],
    "statement": ["date", "date_precision", "place_as_written", "text_original", "translation", "translation_credit"],
    "relevance": ["category", "taxon", "identification", "why_it_matters"],
    "reading": ["method", "spot_checked", "uncertain_readings"],
    "literature": ["verdict", "found_in", "read_and_absent", "unread"],
}
SOURCE_FIELDS = ["source", "extent_read", "not_read", "result", "write_up"]


def load_jsonl(path):
    out = []
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.strip():
            out.append((n, json.loads(line)))
    return out


def check():
    errors = []
    records = load_jsonl(RECORDS)
    seen = set()
    for n, r in records:
        where = f"records.jsonl line {n} ({r.get('id', '?')})"
        for part, keys in REQUIRED.items():
            obj = r if not part else r.get(part)
            if not isinstance(obj, dict):
                errors.append(f"{where}: missing object '{part}'")
                continue
            for k in keys:
                if k not in obj:
                    errors.append(f"{where}: missing field '{(part + '.') if part else ''}{k}'")
        if errors and errors[-1].startswith(where + ": missing object"):
            continue
        if r["id"] in seen:
            errors.append(f"{where}: duplicate id")
        seen.add(r["id"])
        rel, lit, st, rd = r["relevance"], r["literature"], r["statement"], r["reading"]
        if rel["category"] not in CATEGORIES:
            errors.append(f"{where}: bad category {rel['category']!r}")
        if lit["verdict"] not in VERDICTS:
            errors.append(f"{where}: bad verdict {lit['verdict']!r}")
        if r["witness"] not in WITNESS:
            errors.append(f"{where}: bad witness {r['witness']!r}")
        if st["date_precision"] not in PRECISION:
            errors.append(f"{where}: bad date_precision {st['date_precision']!r}")
        if rel["category"] == "extinct_species" and not rel["taxon"]:
            errors.append(f"{where}: extinct_species record needs a taxon")
        if rel["taxon"] is not None and (not isinstance(rel["taxon"], dict) or set(rel["taxon"]) != {"common", "scientific"}):
            errors.append(f"{where}: taxon must be null or have 'common' and 'scientific'")
        if rel["category"] == "context" and rel["why_it_matters"] is None:
            errors.append(f"{where}: why_it_matters must be text")
        if st["translation"] and not st["translation_credit"]:
            errors.append(f"{where}: translation without credit")
        if not isinstance(rd["spot_checked"], bool):
            errors.append(f"{where}: spot_checked must be true or false")
        for k in ("found_in", "read_and_absent", "unread"):
            if not isinstance(lit[k], list):
                errors.append(f"{where}: literature.{k} must be a list")
        for f in lit["found_in"]:
            if not isinstance(f, dict) or set(f) != {"work", "pages"}:
                errors.append(f"{where}: found_in entries need 'work' and 'pages'")
        if lit["verdict"] == "known" and not lit["found_in"]:
            errors.append(f"{where}: verdict 'known' needs found_in")
        if not (REPO / r["write_up"]).is_file():
            errors.append(f"{where}: write_up not found: {r['write_up']}")

    for n, s in load_jsonl(SOURCES):
        for k in SOURCE_FIELDS:
            if k not in s:
                errors.append(f"sources_read.jsonl line {n}: missing '{k}'")
        if "write_up" in s and not (REPO / s["write_up"]).is_file():
            errors.append(f"sources_read.jsonl line {n}: write_up not found: {s['write_up']}")

    works = json.loads(UNREAD.read_text(encoding="utf-8"))
    listed = {}
    for w in works:
        for k in ("work", "citation", "why_not_read", "record_ids"):
            if k not in w:
                errors.append(f"unread_works.json ({w.get('work', '?')}): missing '{k}'")
        listed[w["work"]] = set(w.get("record_ids", []))
    used = {}
    for _, r in records:
        for name in r["literature"]["unread"]:
            used.setdefault(name, set()).add(r["id"])
    for name, ids in used.items():
        if name not in listed:
            errors.append(f"unread work {name!r} is cited by records but missing from unread_works.json")
        elif listed[name] != ids:
            missing = sorted(ids - listed[name])
            extra = sorted(listed[name] - ids)
            errors.append(f"unread work {name!r}: record_ids out of step (not listed: {missing}; listed but not citing: {extra})")
    for name in listed:
        if name not in used:
            errors.append(f"unread_works.json lists {name!r}, which no record cites")
    counts = [len(w["record_ids"]) for w in works]
    if counts != sorted(counts, reverse=True):
        errors.append("unread_works.json is not sorted by number of dependent records")

    for e in errors:
        print("ERROR:", e)
    print(f"{len(records)} records checked; {len(errors)} error(s).")
    return 1 if errors else 0


VERDICT_LABEL = {"known": "Known", "partly_known": "Partly known",
                 "not_found_in_literature_read": "Not found in the literature read"}


def fmt_source(s):
    bits = []
    if s["inventory"]:
        bits.append(f"NA VOC 1.04.02 inv. {s['inventory']}")
    if s["scans"]:
        bits.append("scan" + ("s " if len(s["scans"]) > 1 else " ") + ", ".join(s["scans"]))
    if s["folio"]:
        bits.append(s["folio"])
    head = s["document"]
    return head + (" (" + "; ".join(bits) + ")" if bits else "")


def entry(r):
    s, st, rel, lit, rd = r["source"], r["statement"], r["relevance"], r["literature"], r["reading"]
    out = [f"#### {st['date']} · {fmt_source(s)}", ""]
    out.append(f"`{r['id']}`  ")
    meta = [f"Place: {st['place_as_written']}" if st["place_as_written"] else None,
            f"Witness: {r['witness'].replace('_', ' ')}",
            f"Quantity: {r['quantity']}" if r["quantity"] else None,
            f"Copy: {s['original_or_copy']}"]
    out.append("; ".join(m for m in meta if m) + ".")
    out.append("")
    out.append("> " + st["text_original"].replace("\n", " "))
    out.append("")
    if st["translation"]:
        out.append(f"Translation: {st['translation']} ({st['translation_credit']})")
    else:
        out.append("Translation: none in the write-up.")
    out.append("")
    if rel["category"] != "context":
        out.append(f"Identification: {rel['identification']}")
        out.append("")
    out.append(f"Why it matters: {rel['why_it_matters']}")
    out.append("")
    v = VERDICT_LABEL[lit["verdict"]]
    if lit["found_in"]:
        v += ". Found in: " + "; ".join(f"{f['work']}, {f['pages']}" for f in lit["found_in"])
    v += "."
    if lit["unread"]:
        v += " Unread: " + "; ".join(lit["unread"]) + "."
    out.append(f"Literature: {v}")
    out.append("")
    if rd["uncertain_readings"]:
        out.append("Uncertain readings: " + "; ".join(rd["uncertain_readings"]) + ".")
    else:
        out.append("Uncertain readings: none listed.")
    out.append(f"Reading: {rd['method']}" + ("; spot-checked." if rd["spot_checked"] else "."))
    out.append("")
    if r["notes"]:
        out.append(f"Notes: {r['notes']}")
        out.append("")
    out.append(f"Write-up: `{r['write_up']}`")
    out.append("")
    return out


def digest():
    records = [r for _, r in load_jsonl(RECORDS)]
    works = json.loads(UNREAD.read_text(encoding="utf-8"))
    lines = ["# Findings ledger digest", "",
             "Generated by `ledger.py digest` from `records.jsonl` and `unread_works.json`. Do not edit by hand.",
             "Transcriptions and translations are the agent readings recorded in the write-ups; none has been checked by a historian.", ""]

    lines += ["## Counts", "", "| Category | " + " | ".join(VERDICT_LABEL[v] for v in VERDICTS) + " | Total |",
              "|---|" + "---|" * (len(VERDICTS) + 1)]
    c = Counter((r["relevance"]["category"], r["literature"]["verdict"]) for r in records)
    for cat in CATEGORIES:
        row = [c[(cat, v)] for v in VERDICTS]
        lines.append(f"| {cat} | " + " | ".join(map(str, row)) + f" | {sum(row)} |")
    tot = [sum(c[(cat, v)] for cat in CATEGORIES) for v in VERDICTS]
    lines.append("| Total | " + " | ".join(map(str, tot)) + f" | {sum(tot)} |")
    lines.append("")
    by_taxon = Counter(r["relevance"]["taxon"]["common"] for r in records if r["relevance"]["taxon"])
    lines.append("Records with an extinct taxon: " + "; ".join(f"{k} {v}" for k, v in by_taxon.most_common()) + ".")
    lines.append("")

    lines += ["## Unread works", "", "Sorted by the number of records whose verdict they could change.", "",
              "| Work | Records | Why not read |", "|---|---|---|"]
    for w in works:
        lines.append(f"| {w['citation']} | {len(w['record_ids'])} | {w['why_not_read']} |")
    lines.append("")

    groups = OrderedDict()
    for r in records:
        if r["relevance"]["category"] == "extinct_species":
            t = r["relevance"]["taxon"]
            groups.setdefault(f"{t['common'][0].upper() + t['common'][1:]} ({t['scientific']})", []).append(r)
    order = list(groups.items())
    order.append(("Causes of extinction", [r for r in records if r["relevance"]["category"] == "extinction_cause"]))
    order.append(("Context", [r for r in records if r["relevance"]["category"] == "context"]))
    for title, rs in order:
        rs = sorted(rs, key=lambda r: (r["statement"]["date"], r["id"]))
        lines += [f"## {title}", "", f"{len(rs)} records.", ""]
        for r in rs:
            lines += entry(r)
    DIGEST.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")
    print(f"Wrote {DIGEST.relative_to(REPO)} ({len(records)} records).")
    return 0


def main(argv):
    if len(argv) != 2 or argv[1] not in ("check", "digest"):
        print(__doc__.strip())
        return 2
    return check() if argv[1] == "check" else digest()


if __name__ == "__main__":
    sys.exit(main(sys.argv))
