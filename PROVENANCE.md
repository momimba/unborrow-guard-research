# Provenance and verification

[Overview](README.md) &nbsp;&nbsp; [Results](RESULTS.md) &nbsp;&nbsp; [Versions](GUARDS.md)

This edition combines the 26 December collection, the return-to-1 follow-up and the 28 December Blend V2.1 studies. The reports, journals, signed inputs and raw archives remain private. The public package contains English summaries, diagrams, selected public identifiers and a read-only verifier.

## Sources

| Subject | First-party records used |
|---|---|
| Deployed baseline | Market deployment records, V2 and V2.1 receipts, and the 21 December isolated On Ice study |
| Version comparison | Historical, Strict and Active WASM files, market proof definitions and the 36-case local comparison |
| Market experiments | 26 December On Ice and Active settlement reports, plus 15 two-offer RFQs on the historical V2.1 Guard on 28 December |
| Controlled pool | Transition reports, two distinct cancellation runs, RPC diagnostics, ledger checks and local replays |
| Application | Earlier local settlement and balance checks against a saved V2 receipt, repeated in the combined candidate |
| V2.1 migration | The 35 selected original transactions, two first-party readers, a saved ledger observation and disposable control and VM fixtures |
| First isolated run | Original pause report, 15 finalized transactions, three direct recovery transactions and a position audit |
| REPEAT-01 | `FINAL-REPORT.md`, `FINAL-AUDIT.json`, `DIAGNOSIS.md`, the focused offline fee replay, retirement records, application journal and final browser export |
| Post-expiry check | Read-only protocol 30 RPC data, closed-ledger metadata, public Horizon records and the [sanitized observation](POST-EXPIRY.json) |

## Evidence inventory

The review compared the first-party reports, saved transaction records, original checksums and authorized local research folders. A missing original remains open even when another record supports the same finding.

| Item | Status | What can be established |
|---|---|---|
| Cancellation at 3, return to 1 | Completed | The later report confirms the actual return at L6460049, paired RPC simulations at L6460052 and control settlement at L6460055. The earlier modified copy of L6458987 was local. See the [timeline](TRANSITIONS.md#controlled-testnet-evidence). |
| 26 December two-market RFQs | Recovered privately | The original offline verifier confirmed four signed owner messages and both unused dealer authorizations in the retained private proofs. The two winning authorizations also matched the settlement records. No signed material is distributed here. |
| Original cancelled offers | Open | The first offer’s signed authorization was missing in each run. Both replacement authorizations matched their saved digests. The finalized cancellations cannot authenticate the original offers. |
| ZIP checksums | Partly resolved | Of 17 ZIP copies (16 distinct archives), 15 have matching companion files. The original checksum files for the On Ice summary and the cancellation returning to 0 were absent. Both ZIPs match the consolidated manifest and a later inventory. |
| Return-to-1 audit | Partial | The report digest matched and all eight transactions succeeded. No final manifest or observation beyond expiry was found. The saved 143-ledger scan ended at L6460082 before expiry at L6460216. |
| Filmed V2.1 close | Resolved | The later V2.1 history includes the transaction record for L6457170. The original collection had only the ledger entry. |
| Earlier local checks | Different formats | I3 and the initial Active trials have check logs. RFQ has VM and comparison results. The transition and cancellation runs have separate replay reports. No missing report was recreated. |

The [package manifest](SHA256SUMS) covers only this edition. It does not replace a historical checksum or certify missing evidence. The private proofs stayed in place.

## Local V2.1 method

The [policy matrix](RESULTS.md#v21-status-policy) combines nine saved Active cases with 18 On Ice cases. The new runs used the reviewed [candidate WASM](GUARDS.md#executables) in a protocol 30 Soroban host built offline with Rust 1.100.1 and Soroban SDK 30.1.0.

The fixture opened a loan on a copy of V2.1 at L6423877 using XLM collateral at index 0 and USDC debt at index 3. Each policy had its own local Guard. The host enforced in-memory authorizations and varied the copied status. Checks covered return codes, pool calls, events, writes, debt and balances. The 22 recovery paths are counted separately. The fixtures ran offline.

## Migration evidence and limits

The [reader rehearsal](GUARDS.md#receipt-migration) used the original H21 and A21 proof definitions offline with Node 22.22.0 and Stellar SDK 17.5.0. The earlier reader comparison found that each reader accepted only its own records. The combined application selected the matching reader, checked retained source digests and compared both lookup routes with the decoded records in fresh processes. No original receipt was rewritten. The saved L6486390 observation predates this rehearsal. Its aggregate counts are corroboration, separate from the event checks.

The [paired VM](GUARDS.md#address-isolation) used the two reviewed builds and the copied V2.1 reserves. Deterministic recording for one dealer reused a local host authorization nonce. That case stopped in host authorization and was excluded from the Guard refusal result. A separate dealer reached the debt-share check in both directions. The three-address rotation used distinct fixture authorizations. The [cleanup branches](TRANSITIONS.md#position-cleanup) used a copied status of 0. No new Testnet calls or wallet approvals were needed.

The local application combined original components with a research-only index, separate recovery records and simulated handoff outcomes. Its results cannot certify a live registry, release integration, independent physical storage, complete knowledge of private offers or chain availability after a reset. The [minimal study](TESTNET-PLAN.md) subsequently exercised one isolated pair. Its two issuing addresses remain retired in the research application.

## Provisioning evidence

The L6487035 Testnet read used public ledger entries. The ledger header digest matched Horizon. Token addresses were derived for Testnet and checked against the archived reserve order and live token metadata. The pool, support, historical and Active code bytes matched the reviewed hashes. Code availability and storage lifetimes can change independently of any application decision.

The local provisioning fixture used protocol 30, the archived pool and support builds, both Guard executables, copied asset metadata and synthetic accounts. The asset contract needed the USDC issuer record to initialize a new pool balance. Including the archived issuer entry resolved the initial missing-entry error. The public issuer flags matched at L6487076. The test used mock authorization, fixed prices and synthetic backstop data. It established reserve insertion and supplier accounting only. No signing, network simulation or new deployment took place.

The [rounding analysis](RESULTS.md#four-reserve-provisioning) used the archived pool accounting rules, a constant supplier share count and elapsed times of 60 and 1,200 fixture seconds. The opening debt and interest split are calculated values. Total repayment, supplier withdrawal and the final pool balance were observed in the local VM.

## Isolated study and final observation

The owner copies of the final report, audit and four checkpoint records matched their companion digests. The 19-step browser export matched the application journal projection byte for byte. Its original step numbers 14–32 follow the reused provisioning sequence. The repeat table numbers those approvals 1–19. No browser payload, wallet identifier, signature or private checkpoint is distributed.

The earlier post-approval response was missing. The [resource comparison](TESTNET-PLAN.md#fee-diagnosis) comes from an isolated host replay of the original transaction and the repeat’s recorded rechecks. Exact fee estimates, session recovery and issuance controls are application observations. The owner copies were separate from application files on one host. Off-device custody and independent review cannot be inferred from them.

The final read checked the Testnet history anchor, protocol, contract identities, executable bytes, reserve order, code configuration, balances, account sequences, positions and five quote keys at [L6489551](https://horizon-testnet.stellar.org/ledgers/6489551). A fresh 155-ledger extension linked to the earlier 575. The scan checked ledger headers, transaction and result sets and changes involving the monitored identities through the stated endpoint. The ten original hashes matched closed transactions, RPC results, event commitments, movements and Horizon. The two Guard cancellations transferred no settlement assets. The historical offer left to expire had no terminal entry.

A bounded read cannot establish permanent inactivity, a complete inventory of externally held offers or behavior under a future Testnet reset. A provider exit and a zero share count can coexist with residual cash. The [integer reconciliation](RESULTS.md#post-expiry-verification) explains all four remaining units.

## Counting rules

Count each finalized transaction once by its Testnet hash. Receipt copies, replays and alternative offers add no settlements.

- The 28 December study includes four earlier V2.1 closes at L6425671, L6456684, L6457170 and L6457742. They are excluded from the 15 new rounds.
- The 28 December Proofs report covers 18 bundled receipts and a separate projection of L6457170. These 19 closes comprise 17 H21, one legacy V2 and one isolated On Ice. The [19 earlier V2.1 settlements](RESULTS.md#blend-v21) include the same 17 H21 and two A21. The Proofs update added no settlements and left the Guard and WASM unchanged.
- The first isolated run contributed 18 earlier transactions and no Guard receipt. The repeat contributed ten transactions and four receipts. Historical and Active each produced one settlement and one cancellation. The application’s four simulated receipts and all duplicate reads are excluded.
- The retained V2 Legacy receipt at L6351607 differs from the V2 receipt at L6438057 used for local replay.

Use the [executable hashes, proof versions and public instances](GUARDS.md) to identify each build.

## Checks on 28 December 2026

- All 2,475 files matched the original SHA-256 manifest. All 2,465 source map rows matched the copies. All 2,464 originals within the review folder also matched. One source was outside the review scope. The 28 December study matched all 338 manifest entries. The 20 historical archive entries also matched.
- All 75 earlier distinct linked [Horizon transactions](https://developers.stellar.org/docs/data/apis/horizon/api-reference/retrieve-a-transaction) matched the saved hash, ledger, outcome, envelope and result. The selection includes 69 successes and six failures, comprising five historical rejection tests and a separate withdrawal failure.
- The Stellar SDK reproduced the transaction hashes. The two WASM uploads matched the local builds. Seven creation records identified the contract addresses and constructor policies. The earlier results include 30 settlement events and 20 cancellation events. Repayments are shown in test USDC to seven decimal places.
- The compiled specifications confirmed the [version boundaries](GUARDS.md#compatibility-boundaries). Saved diagnostics support the earlier simulations and regressions. Public settlements alone cannot establish authorization timing or unused offers.
- For this edition the original 35 projections were regenerated from 213 pinned inputs and matched the retained set. The local adapter and repeat manifests matched. The Stellar SDK recomputed all 103 public transaction hashes from Testnet envelopes. All ledger numbers, outcomes and charged fees matched the public result records. All 39 selected V2.1 invocations used their expected Guard and method.
- Horizon served transaction results without event metadata in this check. Earlier event decoding used the retained records. REPEAT-01 also used RPC and closed-ledger metadata. The public register publishes only result digests and selected fields.
- The source project excludes documentation, evidence and branding from its code license. The standalone research package uses the [Apache 2.0 license](LICENSE). [NOTICE](NOTICE) describes its scope, typefaces and marks.

## Independent checks

From the package root, use Python 3.9 or later with the standard library. No environment file, wallet, SDK or private input is needed.

```sh
python3 -B verify.py
python3 -B verify.py --online
```

The first command reads only local files. It checks SHA-256, the public references, the four instance bindings, both receipt keys, counts, amounts and the final observation’s internal consistency. The expected totals are 103 distinct transactions and 39 V2.1 receipts, comprising 21 settlements and 18 cancellations. On macOS, `shasum -a 256 -c SHA256SUMS` independently checks the file digests. On Linux use `sha256sum -c SHA256SUMS`. A local manifest can detect changes relative to this edition. It cannot authenticate itself.

The optional second command adds HTTPS GET requests to Stellar Testnet Horizon. It compares all transaction hashes, ledgers, success flags, fees and SHA-256 digests of the decoded result bytes. It checks the final ledger hash and close time. The verifier retains no network responses. Either command exits nonzero on a mismatch. A network error or unavailable historical record leaves online verification incomplete.

The public verifier does not replay contracts, reconstruct private messages or independently prove event semantics, application behavior or the historical account scan. For an individual check, open a linked ledger label and compare the transaction’s `hash`, `ledger`, `successful` and `fee_charged` with the matching CSV row. [Testnet resets](https://developers.stellar.org/docs/networks) can remove records.
