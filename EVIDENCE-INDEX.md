# Evidence index

Stellar Testnet, 28 December 2026

[Results](RESULTS.md) &nbsp;&nbsp; [Guard identities](GUARDS.md) &nbsp;&nbsp; [Source limitations](PROVENANCE.md#evidence-inventory)

## Selected V2.1 history

A receipt is counted once by its Testnet transaction hash. Each terminal event also has a unique pair of original Guard address and quote hash. A repeated read, a copied file or an alternate proof view contributes no new receipt.

| Instance | Proof version | Settled | Cancelled | Records | Last eligible |
|---|---|---:|---:|---:|---:|
| H21 | `blend-v21-close-v1` | 17 | 15 | 32 | L6484509 |
| A21 | `blend-v21-close-v3` | 2 | 1 | 3 | L6457908 |
| `H*` | `blend-v21-close-v1` | 1 | 1 | 2 | L6489335 |
| `A*` | `blend-v21-close-v3` | 1 | 1 | 2 | L6489513 |
| **Four addresses** | **Two generations** | **21** | **18** | **39** | **L6489513** |

- **Prior 35.** [Four early settlements and one cancellation](RESULTS.md#blend-v21) plus [15 RFQ pairs](RESULTS.md#28-december-rfqs). The two A21 settlements ran at status 1. All 15 later rounds used H21. A read at L6486390 matched the 35 terminal outcomes and their last-modified ledgers after expiry. Eight offers had still been within their time window at L6484424. The archived projections are unchanged.
- **Four additions.** [The repeat](RESULTS.md#repeat-01) produced one settlement and one cancellation for each isolated Guard. The historical offer that expired added no receipt. The repeat used the same two proof definitions on separate addresses and a separate pool. The [post-expiry read](POST-EXPIRY.json) covers the isolated environment only.
- **Aggregate.** Historical v1 accounts for 18 settlements and 16 cancellations. Active v3 accounts for three settlements and two cancellations. Each version-specific reader returned the same records through both lookup routes. Application checks are described in [Guard compatibility](GUARDS.md#receipt-migration).

## Public transaction register

Each row of [TRANSACTIONS.csv](TRANSACTIONS.csv) corresponds to one hash. The linked tables carry the same 103 hashes, each in one canonical place. This selection covers the study’s public claims. It omits unrelated account activity.

| Selection | Transactions | Successful | Failed | Guard settlements | Guard cancellations | V2.1 receipts |
|---|---:|---:|---:|---:|---:|---:|
| archive | 75 | 69 | 6 | 30 | 20 | 35 |
| prior-run | 18 | 18 | 0 | 0 | 0 | 0 |
| repeat-01 | 10 | 10 | 0 | 2 | 2 | 4 |
| **Distinct** | **103** | **97** | **6** | **32** | **22** | **39** |

The earlier selection and REPEAT-01 account for 85 transactions. The [other 18](TESTNET-PLAN.md#first-attempt) document provisioning, the first loan and direct recovery. The 13 setup transactions appear only in that group. The stopped settlement was never submitted. Five historical V2 negative tests and one withdrawal failure account for all six included failures.

- `result_sha256` hashes the decoded bytes of Horizon’s `result_xdr`. Fees use stroops. One stroop equals 0.0000001 XLM.
- `guard` and `event` identify the selected Guard outcomes across markets. They are empty for other operations. The event names abbreviate `QuoteSettled` and `QuoteCancelled`.
- `version`, `quote_hash` and `expiry` apply to the 39 V2.1 records. Only their 21 settlements have asset amounts. Values use seven decimal places. A cancellation has no payment.
- The [last ledger summary](POST-EXPIRY.json) uses integer units in reserve order, seven decimals per token. [Transitions](TRANSITIONS.md#isolated-v21-handoff) describes the separate application checks.

## Other evidence

The [earlier controlled pool](TRANSITIONS.md#controlled-testnet-evidence) used a different reserve layout. Its return-to-1 observation ended before expiry. The isolated scan does not extend it. The [V2 legacy evidence](RESULTS.md#v2-legacy) stays separate. The 65 RPC estimates, trial refusals, local replays and unselected RFQ alternatives add no transactions.

## Local checks

| Question | Evidence | Result and boundary |
|---|---|---|
| Which statuses pass? | [Policy matrix](RESULTS.md#v21-status-policy) and [recovery paths](TRANSITIONS.md#local-recovery-checks) | Existing 27 cases and 22 paths retained. Direct changes to a copied status do not prove a live transition. |
| Can both generations stay readable? | [Receipt migration](GUARDS.md#receipt-migration) | The same read-only application returned all 35 records after restart and rollback. Both lookup routes agreed. The 32 historical projections stayed identical. |
| Can state move to another address? | [Paired Guard fixtures](GUARDS.md#address-isolation) | Two directions on one copied loan, then a separate three-address rotation. Even identical Active builds had separate histories. |
| What if a process or store fails? | [Recovery rehearsal](TRANSITIONS.md#migration-recovery) | 29 lifecycle checks and 48 interruption or rejection checks. Recovery required an independent surviving record. These are local controls on one machine. |
| Can a new pool reproduce the reserve order? | [Provisioning and supplier exit](RESULTS.md#four-reserve-provisioning) | Four indices matched in memory. Both Guards selected 3. Empty shares coexisted with one remaining token unit. |
| Can the proposed positions be cleared? | [Unwind](TRANSITIONS.md#position-cleanup) | Two branches of one six-loan fixture ended with empty positions. No network fees or live liquidity were tested. |
| Can a session survive interruption? | Isolated adapter, 104 checks | Mock approvals, one recovery and four synthetic receipts. Their amounts and events are excluded from the Testnet register. |

The [verification instructions](PROVENANCE.md#independent-checks) explain what can be checked without private data.
