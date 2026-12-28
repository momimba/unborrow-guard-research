# Which Guard ran?

[Results matrix](RESULTS.md) &nbsp;&nbsp; [Status changes and cancellation](TRANSITIONS.md)

The Rust package name and version, `close_quote_guard 1.0.0`, span multiple builds. To identify a run, match the WASM SHA-256, the constructor policy and the contract address. V2 and V2.1 here name Blend markets. The proof identifiers below belong to Unborrow’s market records.

## Executables

| Build | Bytes | WASM SHA-256 | Testnet upload |
|---|---:|---|---|
| Historical, deployed baseline | 8,906 | `c58ae7692016e22625e4f250304f939efe382d482ede0bbaa1a3bcf3fd84dd1b` | [L6349017](https://horizon-testnet.stellar.org/transactions/7d2e62ed01b9eed6e289b3ef04e52efa4081ab74dab013d98a5f4c692440eb9b) |
| Strict, local candidate | 9,469 | `d0197ca75cfcca037fb169730b4e6f70d3b4564593250c3e0ada9b8dbdfbc466` | Local only |
| Active / I2 / I3, research candidate | 10,289 | `7c7f957650cdd4ae8ae7d648f17e79181dbfe7e6847379e48de0ed376558a284` | [L6456048](https://horizon-testnet.stellar.org/transactions/4fc59a2ffb6327be8f55b2f2a60c241affe9df3964cb41d9e05eb0e73c8c7a61) |

| Market | Historical | Strict | Active |
|---|---|---|---|
| V2 legacy | `blend-v2-close-v1` | `blend-v2-close-v2` | `blend-v2-close-v3` |
| V2.1 | `blend-v21-close-v1` | `blend-v21-close-v2` | `blend-v21-close-v3` |

## Testnet instances

The first two rows identify the deployed market Guards during the study. H was a separate historical control. I3, A2, A21 and Controlled Active ran the policy candidate. The final two addresses belong to the isolated V2.1-layout study. An asterisk identifies the isolated instance of a proof generation.

| Key | Market and Guard policy | Public contract ID | Creation |
|---|---|---|---|
| H2 | V2 legacy, historical | `CAPT2G4ERIK4XXL4GUC532DJ6CQ4CV5AXZQ3JTBESUWWOAGDDF6PSLAB` | [L6349018](https://horizon-testnet.stellar.org/transactions/c59ddffd1587c71022f40c4696dd03a2e4ac834ea055915011daae69f96cd3cf) |
| H21 | V2.1, historical | `CBOIJK3VPENMIU7F7DY75V3UVL4JDOGITTY5MXZOLXS4DJYZ5VY7ENTC` | [L6424626](https://horizon-testnet.stellar.org/transactions/fff4cb2ebef483650b6371062a4688a669dce2becd7394672587115f2ee919ae) |
| H | Isolated, historical | `CCE5QYVFDKNIMRVVIEUGPEPYWMXSCNZ3QSUG6ITYYVLNLY3MXLW4ZDPL` | [L6367095](https://horizon-testnet.stellar.org/transactions/80ff9a24bd88f41de63352eb58193853af24fed0e66110bfa3051fe7a387b945) |
| I3 | Controlled, `BackstopOnIce {3}` | `CAHBFGWJOJFCM7WD4MMPQQI3Y45N4EYUB7E25PCXHAF7QZYW3DU4YMU4` | [L6456051](https://horizon-testnet.stellar.org/transactions/b46bf948ce1c7d2b031986843ee52079574dc54b079474df0bd4fbfa132591f4) |
| A2 | V2 legacy, `Active {0,1}` | `CC7POA2B77O32SRGVZNTS26AU7NZIAXQZN4VJH5EVMKNRVPXX5BDFRXU` | [L6456541](https://horizon-testnet.stellar.org/transactions/39e0acebdda73080f11235b532fa1e418a57ce3c960d5aa91a078d9bc3fc0d35) |
| A21 | V2.1, `Active {0,1}` | `CDUQUEINEHZIPGBRSLB3HBE64DEY5M2OPIZWK2BL3UNYXCHQPA2KYAMP` | [L6456544](https://horizon-testnet.stellar.org/transactions/f1e8e1694ca70d14bd5504faa61ffdb9c27eea88287218fd4341187260da52b9) |
| Controlled Active | Controlled, `Active {0,1}` | `CCPHP5IXW7CDR4TEO3Z5OK4EOBHTCFH2TOMP2Y53VWKLJWGN7VLMUQPS` | [L6458262](https://horizon-testnet.stellar.org/transactions/94f4138503b6d87fc766ed86ee29dceee2b62d7468afe9a9f82c524be181d4e1) |
| `H*` | Isolated V2.1, historical | `CAQUEPMFGW37RZ7HIISJJISJXRJYLCOAN7J3XSRZYYAXAC5GCXNMKEAN` | [L6488538](TESTNET-PLAN.md#first-attempt) |
| `A*` | Isolated V2.1, `Active {0,1}` | `CA4URQROQDA7SBMZOHSKXDGJDCQMQAQBSWYGOOQHDDZXH7C764UOFOCZ` | [L6488540](TESTNET-PLAN.md#first-attempt) |

| Receipt group | Pool contract ID | Debt index |
|---|---|---:|
| H21 and A21 (35 prior records) | `CB3447A446DY3USGWPIDXTNQHF5EX24XDQA2EN6TAZP62JTPBTNOA52Q` | 3 |
| `H*` and `A*` (four new receipts) | `CD4W6APRWMJP4RT5IJUWVVD6D72MYOW5OZHNZ3AIGJMZLU2X4HV7FFJW` | 3 |

`H*` used `blend-v21-close-v1` with the historical executable. `A*` used `blend-v21-close-v3` with the policy executable and the Active constructor. The isolated application required pool status 0 for both. The Active Guard itself accepts 0 or 1. Its Testnet deployment is a research candidate.

I3 and Controlled Active shared a test pool but had different policies and addresses. A quote’s identity includes the Guard address. A result from one instance cannot establish execution on another.

The [28 December RFQs](RESULTS.md#28-december-rfqs) used H21. A pool observation of 1 in application checks does not imply that the Guard checked it. A21 enforced the Active policy in the separate 26 December trials.

## Compatibility boundaries

All three compiled interfaces preserve the ten quote fields, `QuoteStatus`, the `QuoteSettled` and `QuoteCancelled` events, and the argument and return types of `quote_hash`, `quote_status`, `cancel_quote` and `execute_close`. Error codes 1–12 retain their meanings. Each build has a different constructor and a different `config()` return layout.

| V2.1 proof version | Constructor after pool and two assets | Configuration and execution |
|---|---|---|
| v1 (H21 and `H*`) | No fourth argument | Four fields including the debt index. No Guard status check. |
| v2 (Strict) | Numeric `allowed_status` | Adds one pinned status. The V2.1 fixture used 1. Local only. |
| v3 (Active candidate) | Named `status_policy` | Adds a policy field to the v1 layout. A21 and `A*` accept 0 or 1. I2 and I3 require separate instances. |

The v2 and v3 fourth arguments are incompatible. None of the reviewed interfaces exposes an in-place upgrade or a change of policy. Both candidates can return `#13 PoolStatusNotAllowed` before settlement when the status is disallowed or the pool configuration cannot be read. The extra read changes resource requirements. Recheck the transaction footprint, fees and available headroom.

**A quote stays with its original Guard.** Its hash includes the contract address. Identical terms on another address give a different hash. Authorizations, cancellation records and settlement state do not transfer. Historical receipts keep their original proof version. Never relabel a v1 record or route a pending attempt to a replacement instance.

The local compatibility checks preserved the encoding and authorization structure of 18 historical quotes from the earlier archive (16 V2, one V2.1 and one isolated On Ice). This sample predates the [28 December Proofs collection](PROVENANCE.md#counting-rules). All 72 candidate hash comparisons differed from their historical counterparts. The compatible reader handled synthetic candidate records after rollback. The original v1 reader rejected them. These checks used local execution and saved records.

## Receipt migration

The read-only research application identified H21 or A21 from the original invocation and dispatched to the corresponding proof reader. It checked the network, pool, assets, version, executable binding, fee, transaction hash, ledger, quote and matching terminal event. Settlements also reconciled the repayment, refund and collateral payout with zero remaining debt and debt shares. A cancellation records no repayment.

The H21-only index held 32 records. A forced exit during indexing left those 32 intact. After migration, lookups by transaction hash and by **original Guard plus quote hash** returned the same [35 records](EVIDENCE-INDEX.md#selected-v21-history) across restart, an interrupted control update, rollback and two rebuilds. The H21 subset was unchanged. Conflicting versions, wrong addresses, ambiguous lookups and incomplete projections were rejected. A valid older index also blocked new work. Rollback kept the two readers available.

**REPEAT-01.** The isolated application added four terminal records under two fresh addresses. Together the two readers found all 39 Testnet records by transaction hash and by original Guard plus quote hash. The control receipt kept the same digest at both retirements and after restart. A wrong address or version failed the lookup. The private evidence includes a separate four-receipt local rehearsal. Those synthetic outcomes are excluded.

## Address isolation

Two local instances shared one copied V2.1 loan. In both directions identical ten-field terms had different quote hashes. Cancellation affected only its own address. A separate authorized offer on the other address could settle. When one offer settled first, a second dealer’s still-open offer on the other Guard returned `#9 DebtSharesMismatch`. That refusal produced no writes or settlement events. It left the second offer open for cancellation.

An open offer could execute at its expiry ledger. One ledger later it returned `#6` while stored as `Open`. Settled and cancelled records retained `#7` and `#8`. A separate rotation used three local addresses, one historical and two Active. Each had one cancellation and one expiry. The two Active instances shared code and configuration, yet retained distinct histories. The continuity position and balances were unchanged. These were VM checks. The reverse direction was a control only.

## Local policy comparison

The historical Guard relied on Blend’s action checks. Repayment and collateral withdrawal could still succeed at status 3. Both candidates read the pool’s **current** status before settlement. Strict accepts one value chosen for the instance. Active accepts both Admin Active (0) and Backstop Active (1). Separate On Ice policies accept either Admin On Ice (2) or Backstop On Ice (3), each on its own instance.

The earlier local Soroban virtual machine (VM) regression tested an otherwise eligible close at nine values per fixture. These included 0–3, Frozen (4 and 5), Setup (6) and two unknown values (7 and 4,294,967,295). Cells list the statuses that passed.

| Fixture | Historical | Strict | Policy-based candidate |
|---|---|---|---|
| V2 legacy | All nine | 0 | Active {0, 1} |
| V2.1 | All nine | 1 | Active {0, 1} |
| Isolated I2 | All nine | 2 | AdminOnIce {2} |
| Isolated I3 | All nine | 3 | BackstopOnIce {3} |
| **Accepted cases** | **36/36** | **4/36** | **6/36** |

These totals describe the original four fixtures. The [V2.1 policy matrix](RESULTS.md#v21-status-policy) reuses the V2.1 Active row and adds two local On Ice instances with the V2.1 reserve order. I2 and I3 name policies there. The I3 address above belongs to the separate Testnet pool. None of these checks establishes continuous status throughout a quote’s lifetime.

## Migration prerequisites

For a future V2.1 migration, keep the research instances outside the release. Each issuing address moves one way through `prepared → issuing → draining → retired`. These states govern the application. Neither retirement nor a status refusal revokes an existing authorization on the original Guard.

1. **Prepare readers first.** Support mixed histories while rejecting mismatched versions. Keep Strict fixtures separate from finalized records. Bind each record to its original network history, pool, Guard address, executable hash, proof version and policy. Keep historical receipt verification available. Show both allowed statuses to both parties before approval.
2. **Verify a new Guard address.** Independently confirm the constructor and configuration, network and protocol, pool code, V2.1 reserve order, XLM index 0, USDC index 3, oracle, backstop and ledger-entry lifetimes. Check settlement, refusal, cancellation, expiry, archived receipts and resource limits for that exact instance. Require separate approval for issuance.
3. **Pause and drain.** Stop new requests, authorizations, selection and dispatch on all old workers. Account for every potentially authorized offer, including replaced and unselected quotes, and every in-flight attempt. Preserve the exact terms privately for dealer cancellation. Reconcile each uncertain submission by its original transaction hash without resending. A missing lookup leaves the attempt unresolved.
4. **Prove each outcome.** On the original Guard, match a finalized settlement or dealer cancellation to its event, quote hash and terminal state. Otherwise prove a closed ledger strictly beyond expiry in the same network history. Equality still permits execution. An `Open` response alone says nothing about expiry. Expiry alone cannot resolve an unknown submission. Any missing inventory or unresolved attempt keeps issuance paused.
5. **Retire before enabling.** Independently reconcile the inventory, permanently retire the old issuer and allow one approved generation per pool. Start with fresh terms, nonce and authorizations. Check the address and generation before authorization and again at dispatch. Reject stale workers. If the registry is unavailable, stop issuance and dispatch.

## Rollback and outstanding risks

The [isolated run](RESULTS.md#repeat-01) ended with both issuers retired and the application serving reads only. Both contract instances remain on Testnet. No contract code or ledger state was rolled back.

Pause on a binding mismatch, unexpected execution, inconsistent receipt, stale checkpoint, lost history or inadequate resources. Keep compatible readers and reconciliation available. Drain the candidate under the same rules. Restore application functionality in read-only mode first. A retired address stays retired. Any later issuance needs a fresh verified address and a new approval. Reverting to v1 behavior would remove the Guard status check.

The prior 220 session cases covered both market versions. The [new local recovery checks](TRANSITIONS.md#migration-recovery) show why a separate retirement history matters. The original journal and checkpoint could agree on an obsolete issuer. Keep the latest independently reviewed revision outside the application restore process. If its history or the complete offer inventory is unavailable, stop.

A single-host trial cannot establish coordination across live hosts or the absence of externally held authorizations. The reviewed contracts have no global revocation mechanism. If all outstanding authorizations must be revocable, migration remains blocked. See the [open work](RESULTS.md#completed-and-open-work) and [Testnet limits](TRANSITIONS.md#remaining-gaps).
