"""Verify the frozen research edition. Only --online reads Stellar Testnet Horizon."""

import argparse
import base64
import csv
import hashlib
import http.client
import json
import re
import ssl
import sys
import time
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parent
FILES = {
    "README.md", "RESULTS.md", "EVIDENCE-INDEX.md", "GUARDS.md", "PROVENANCE.md",
    "TESTNET-PLAN.md", "TRANSITIONS.md", "LICENSE", "NOTICE", "verify.py",
    "Unborrow-Guard-Research.pdf", "settlement.svg", "evidence-coverage.svg",
    "guard-generations.svg", "evidence-coverage-mobile.svg", "TRANSACTIONS.csv", "POST-EXPIRY.json",
}
HOST = "horizon-testnet.stellar.org"
PREFIX = f"https://{HOST}/transactions/"
LINK = re.compile(r"\[L([0-9]+)( FAILED)?\]\(" + re.escape(PREFIX) + r"([a-f0-9]{64})\)")
HEX = re.compile("[0-9a-f]{64}")
COLUMNS = ("selection ledger transaction successful fee_stroops result_sha256 guard event "
           "version quote_hash expiry cap_usdc paid_usdc refund_usdc payout_xlm").split()
# Instance identity is independent of the executable and proof version.
INSTANCES = {
    "H21": ("CBOIJK3VPENMIU7F7DY75V3UVL4JDOGITTY5MXZOLXS4DJYZ5VY7ENTC", 1, 17, 15, 6484509),
    "A21": ("CDUQUEINEHZIPGBRSLB3HBE64DEY5M2OPIZWK2BL3UNYXCHQPA2KYAMP", 3, 2, 1, 6457908),
    "H*": ("CAQUEPMFGW37RZ7HIISJJISJXRJYLCOAN7J3XSRZYYAXAC5GCXNMKEAN", 1, 1, 1, 6489335),
    "A*": ("CA4URQROQDA7SBMZOHSKXDGJDCQMQAQBSWYGOOQHDDZXH7C764UOFOCZ", 3, 1, 1, 6489513),
}
WASM = {1: "c58ae7692016e22625e4f250304f939efe382d482ede0bbaa1a3bcf3fd84dd1b",
        3: "7c7f957650cdd4ae8ae7d648f17e79181dbfe7e6847379e48de0ed376558a284"}
POOL = "CD4W6APRWMJP4RT5IJUWVVD6D72MYOW5OZHNZ3AIGJMZLU2X4HV7FFJW"
PRIOR_POOL = "CB3447A446DY3USGWPIDXTNQHF5EX24XDQA2EN6TAZP62JTPBTNOA52Q"


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def text(name):
    return (ROOT / name).read_text(encoding="utf-8")


def sha(data):
    return hashlib.sha256(data).hexdigest()


def check_files():
    for name in sorted(FILES | {"SHA256SUMS"}):
        p = ROOT / name
        require(p.is_file() and not p.is_symlink(), f"Expected a regular file for {name}")
    entries = {}
    for line in text("SHA256SUMS").splitlines():
        digest, _, name = line.partition("  ")
        require(HEX.fullmatch(digest) and name in FILES and name not in entries, "Invalid manifest")
        entries[name] = digest
    require(entries.keys() == FILES, "Incomplete manifest")
    for name, digest in entries.items():
        require(sha((ROOT / name).read_bytes()) == digest, f"Checksum mismatch for {name}")


def references():
    refs = {}
    for name in sorted(FILES):
        if not name.endswith(".md"):
            continue
        doc = text(name)
        matches = LINK.findall(doc)
        require(len(matches) == doc.count(PREFIX), f"Malformed transaction reference in {name}")
        for ledger, failed, tx in matches:
            require(tx not in refs, f"Duplicate transaction at L{ledger}")
            refs[tx] = (int(ledger), not failed)
    failures = sorted(n for n, ok in refs.values() if not ok)
    require(len(refs) == 103 and failures == [6349050, 6349051, 6349052, 6349054, 6349061, 6456557],
            "Expected 103 distinct transactions and six historical failures")
    return refs


def units(value):
    require(re.fullmatch(r"(?:0|[1-9][0-9]*)\.[0-9]{7}", value), "Expected seven decimals")
    return int(value.replace(".", ""))


def table(doc):
    for line in doc.splitlines():
        if line.startswith("| ") and line.endswith(" |"):
            yield [c.strip().strip("`") for c in line[1:-1].split("|")]


def inventory(refs):
    with (ROOT / "TRANSACTIONS.csv").open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file, strict=True)
        require(reader.fieldnames == COLUMNS, "Unexpected register columns")
        rows = list(reader)
    require(len(rows) == len(refs) and all(None not in r and None not in r.values() for r in rows),
            "Wrong register length or malformed row")
    require({r["transaction"] for r in rows} == set(refs), "Register and linked hashes differ")
    groups = Counter()
    events = Counter()
    keys = set()
    for r in rows:
        number, ok = refs[r["transaction"]]
        where = f"L{number}"
        require(r["ledger"] == str(number) and r["successful"] == str(ok).lower(),
                f"Ledger or success mismatch at {where}")
        require(HEX.fullmatch(r["result_sha256"]) and re.fullmatch("[1-9][0-9]*", r["fee_stroops"]),
                f"Invalid result digest or fee at {where}")
        kind = "archive" if number < 6488515 else "prior-run" if number < 6488822 else "repeat-01"
        require(r["selection"] == kind, f"Selection mismatch at {where}")
        groups[kind] += 1
        g, e = r["guard"], r["event"]
        if e:
            require(ok and g and e in ("Settled", "Cancelled"), f"Unexpected event at {where}")
            events[g, e] += 1
        else:
            require(not g, f"Unexpected issuer at {where}")
        if g not in INSTANCES:
            require(not any(r[k] for k in COLUMNS[8:]), f"Out-of-scope V2.1 data at {where}")
            continue
        address, gen, _, _, _ = INSTANCES[g]
        require(kind == ("repeat-01" if g.endswith("*") else "archive"), "Wrong pool group")
        require(r["version"] == f"blend-v21-close-v{gen}", f"Wrong version at {where}")
        key = (address, r["quote_hash"])
        require(HEX.fullmatch(key[1]) and key not in keys, f"Invalid or duplicate quote at {where}")
        keys.add(key)
        require(int(r["expiry"]) >= number, f"Late receipt at {where}")
        if e == "Settled":
            cap, paid, refund, payout = [units(r[k]) for k in COLUMNS[11:]]
            require(paid > 0 and payout > 0 and cap == paid + refund, f"Bad amounts at {where}")
        else:
            require(not any(r[k] for k in COLUMNS[11:]), f"Payment on cancellation at {where}")
    require(groups == {"archive": 75, "prior-run": 18, "repeat-01": 10}, "Selection counts differ")
    expected = {"H2": (3, 1), "A2": (2, 1), "H": (1, 0), "I3": (1, 0), "Controlled Active": (4, 2)}
    expected.update({k: v[2:4] for k, v in INSTANCES.items()})
    for label, (s, c) in expected.items():
        require((events[label, "Settled"], events[label, "Cancelled"]) == (s, c),
                f"Inconsistent outcomes for {label}")
    require(sum(events.values()) == 54 and len(keys) == 39, "Incorrect event or receipt count")
    return rows


def reconcile(rows):
    index = list(table(text("EVIDENCE-INDEX.md")))
    guards = list(table(text("GUARDS.md")))
    results = text("RESULTS.md")
    v21 = [r for r in rows if r["version"]]
    require(["V2.1"] + [f"blend-v21-close-v{n}" for n in (1, 2, 3)] in guards, "Schema mismatch")
    for label, (address, gen, s, c, end) in INSTANCES.items():
        require(any(row[0] == label and row[2] == address for row in guards),
                f"Wrong contract for {label}")
        build = "Historical" if gen == 1 else "Active / I2 / I3"
        require(any(row[0].startswith(build) and row[2] == WASM[gen] for row in guards),
                "Executable digest mismatch")
        group = [r for r in v21 if r["guard"] == label]
        require(max(int(r["expiry"]) for r in group) == end, f"Expiry mismatch for {label}")
        require([label, f"blend-v21-close-v{gen}", str(s), str(c), str(s+c), f"L{end}"] in index,
                f"Index mismatch for {label}")
    require(all(any(row[1:3] == [p, "3"] for row in guards) for p in (POOL, PRIOR_POOL)),
            "Pool or reserve mismatch")
    require(["**Four addresses**", "**Two generations**", "**21**", "**18**", "**39**",
             "**L6489513**"] in index, "Receipt summary mismatch")
    for selection in ("archive", "prior-run", "repeat-01"):
        group = [r for r in rows if r["selection"] == selection]
        ok = sum(r["successful"] == "true" for r in group)
        counts = [len(group), ok, len(group)-ok, sum(r["event"] == "Settled" for r in group),
                  sum(r["event"] == "Cancelled" for r in group), sum(bool(r["version"]) for r in group)]
        require([selection] + list(map(str, counts)) in index, "Register index mismatch")
    by_tx = {r["transaction"]: r for r in v21}
    used = set()

    def match(link, guard, event, amount=""):
        ledger, failed, tx = link
        r = by_tx[tx]
        require(not failed and tx not in used and r["guard"] == guard and r["event"] == event
                and r["paid_usdc"] == amount, f"Inconsistent earlier receipt at L{ledger}")
        used.add(tx)

    early, _, later = results.partition("### Blend V2.1")[2].partition("### 28 December RFQs")
    for row in table(early):
        if row[0] == "Case":
            continue
        links = LINK.findall(row[2])
        match(links[0], row[1], "Settled", row[3])
        if len(links) == 2:
            match(links[1], row[1], "Cancelled")
    later = later.partition("### Isolated Testnet pools")[0]
    rounds = [r for r in table(later) if r[0].isdigit()]
    require("**H21** (`blend-v21-close-v1`)" in later and [r[0] for r in rounds] ==
            list(map(str, range(1, 16))), "RFQ issuer or numbering mismatch")
    for _, _, paid, simulated, close, cancel in rounds:
        a, b = LINK.findall(close)[0], LINK.findall(cancel)[0]
        require(int(simulated[1:]) < int(a[0]) < int(b[0]), "Wrong RFQ order")
        match(a, "H21", "Settled", paid)
        match(b, "H21", "Cancelled")
    require(used == {r["transaction"] for r in v21 if r["selection"] == "archive"}
            and len(used) == 35, "Incomplete prior selection")
    require(sum(units(by_tx[t]["paid_usdc"]) for t in used if by_tx[t]["paid_usdc"]) == 11896258154,
            "Historical repayment total differs")
    recent = [r for r in v21 if r["selection"] == "repeat-01"]
    expected = []
    for r in recent:
        label = "Historical v1" if r["guard"] == "H*" else "Active v3"
        expected.append([label, r["event"], r["ledger"]] +
                        [r[k] or "—" for k in ("paid_usdc", "refund_usdc", "payout_xlm")])
    actual = [r for r in table(results) if r[0] in ("Historical v1", "Active v3")]
    require(actual == expected and [r["ledger"] for r in recent] ==
            ["6489187", "6489204", "6489369", "6489373"], "Repeat receipt table differs")
    for kind, doc, steps, total in (
        ("prior-run", text("TESTNET-PLAN.md"), list(range(1, 19)), 15613008),
        ("repeat-01", results.partition("### Four Guard receipts")[0],
         [1, 2, 5, 6, 7, 11, 16, 17, 18, 19], 2821749),
    ):
        group = [r for r in rows if r["selection"] == kind]
        ledger_rows = [r for r in table(doc) if r[0].isdigit()]
        require([int(r[0]) for r in ledger_rows] == steps, "Wrong step sequence")
        for r, entry in zip(group, ledger_rows):
            require(LINK.fullmatch(entry[2]).group(3) == r["transaction"]
                    and units(entry[3]) == int(r["fee_stroops"]), f"Step mismatch in {kind}")
        require(sum(int(r["fee_stroops"]) for r in group) == total, f"Wrong fees in {kind}")
    return recent


def observation(recent):
    data = json.loads(text("POST-EXPIRY.json"))
    end, span = data["ledger"], data["range"]
    require(data["network"] == "Stellar Testnet" and data["protocol"] == 30 and data["pool"] == POOL
            and data["study"] == "REPEAT-01" and data["status"] == 0, "Study identity differs")
    require(end == 6489551 and HEX.fullmatch(data["ledger_hash"]) and
            max(int(r["expiry"]) for r in recent) == data["last_eligible_ledger"] == 6489513 < end,
            "Invalid final observation")
    require(span == dict(start=6488822, prior_end=6489396, added=155, total=730, accounts=4,
                         instances=4, expected_transactions=10, unexpected_transactions=0)
            and end-span["start"]+1 == span["total"] and end-span["prior_end"] == span["added"],
            "Ledger range differs")
    require(data["reserve_order"] == ["XLM", "wETH", "wBTC", "USDC"] and data["enabled_indices"] == [0, 3]
            and data["reserve_cash_units"] == [0, 0, 0, 4]
            and data["remaining_shares"] == dict(debt=0, collateral=0, supplier=0)
            and data["unchanged_balances_and_sequences"] is True, "Position mismatch")
    require(data["terminal_entries"] == dict(settled=2, cancelled=2) and
            data["expired_without_entry"] == 1, "Offer inventory differs")
    require(data["repeat_fee_stroops"] == 2821749 and data["repeat_bid_stroops"] == 3378148,
            "Fee summary differs")
    paid = [r for r in recent if r["event"] == "Settled"]
    require([units(r["paid_usdc"]) for r in paid] == [10000001, 10000003]
            and all(units(r["cap_usdc"]) == 10050000 and units(r["payout_xlm"]) == 25012345
                    for r in paid), "Settlement amounts differ")
    require(data["usdc_units"] == dict(conversion=2, supply_rounding=2, backstop=0, unexplained=0)
            and sum(data["usdc_units"].values()) == data["reserve_cash_units"][3] ==
            sum(units(r["paid_usdc"]) - 10000000 for r in paid), "USDC reconciliation differs")
    return data


def check_online(rows, snap):
    context = ssl.create_default_context()
    if sys.platform == "darwin" and not context.get_ca_certs():
        context.load_verify_locations("/etc/ssl/cert.pem")
    conn = http.client.HTTPSConnection(HOST, timeout=18, context=context)

    def get(path):
        # Paths contain validated hashes or the fixed ledger number. Never follow redirects.
        for attempt in range(3):
            try:
                conn.request("GET", path, headers={"Accept": "application/json"})
                resp = conn.getresponse()
                if resp.status == 200:
                    return json.loads(resp.read())
                conn.close()
                if resp.status not in (429, 502, 503, 504) or attempt == 2:
                    raise ValueError(f"HTTP {resp.status} at {path}")
            except (OSError, http.client.HTTPException):
                conn.close()
                if attempt == 2:
                    raise
            time.sleep(1 + attempt)

    try:
        for r in rows:
            h, n = r["transaction"], int(r["ledger"])
            record = get("/transactions/" + h)
            require(record["hash"] == h and record["ledger"] == n and
                    record["successful"] is (r["successful"] == "true") and
                    str(record["fee_charged"]) == r["fee_stroops"] and
                    sha(base64.b64decode(record["result_xdr"], validate=True)) == r["result_sha256"],
                    f"Horizon mismatch at L{n}")
        last = get("/ledgers/" + str(snap["ledger"]))
        require(last["sequence"] == snap["ledger"] and last["hash"] == snap["ledger_hash"]
                and last["closed_at"] == snap["observed_utc"], "Final ledger mismatch")
    finally:
        conn.close()
    print(f"Horizon matched {len(rows)} transactions and ledger {snap['ledger']}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--online", action="store_true", help="also read public Testnet Horizon records")
    args = parser.parse_args()
    check_files()
    rows = inventory(references())
    snap = observation(reconcile(rows))
    print(f"Checked {len(FILES)} files and {len(rows)} distinct transactions, including 6 failures.")
    print("Matched 39 V2.1 receipts (21 settlements and 18 cancellations).")
    print("The archived observation reconciles through L6489551.", flush=True)
    if args.online:
        check_online(rows, snap)


if __name__ == "__main__":
    try:
        main()
    except (OSError, http.client.HTTPException, csv.Error, KeyError, ValueError,
            TypeError, IndexError, AttributeError) as error:
        sys.exit(f"Verification incomplete. {error}")
