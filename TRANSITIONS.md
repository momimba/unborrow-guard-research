# Status changes and quote cancellation

[Results matrix](RESULTS.md) &nbsp;&nbsp; [Guard identifiers](GUARDS.md)

**A status refusal leaves the quote open.** An eligible quote can settle when the pool returns to an allowed status. Dealer cancellation keeps that quote blocked.

## Isolated V2.1 handoff

The isolated pool stayed at status 0 throughout [REPEAT-01](RESULTS.md#repeat-01). The application changed which Guard could issue a quote. Pool status and application issuance are separate controls.

| Stage | Finalized or read from Testnet | Application evidence |
|---|---|---|
| Historical control | Settlement at L6489187 and residual withdrawal at L6489190 | The v1 receipt became the unchanged control. |
| Continuity loan | Loan opened at L6489193. One historical offer was cancelled at L6489204. At L6489242, the second was past its last eligible ledger L6489241 and had no entry. | The application stopped issuing quotes on `H*`, reconciled both offers and retired that address before enabling `A*`. |
| Recovery | The same loan stayed open with 9,999,998 debt-share units. | A fresh v3 request received two offers. After interruption, access rotated once. The request, both offers, expiry and debt shares were preserved. |
| Active candidate | Settlement at L6489369 and cancellation at L6489373. The residual withdrawal finalized at L6489377. | The application retired `A*` and rejected both stale issuers after a cold restart. No live sessions or pending attempts remained. |
| Exit | Redemption at L6489390 cleared supplier shares. The [last observation](RESULTS.md#post-expiry-verification) confirmed the position and quote states beyond L6489513. | The read-only application retained all 39 records. The provider withdrawal used the pool directly, without resuming Guard issuance. |

The five offers produced four distinct receipts. The expired offer had no terminal event. Recovery, checkpoint order and read-only rollback come from the application journal. The Testnet transactions establish the asset movements and the Guard outcomes.

## Local recovery checks

On 28 December, a **local V2.1 snapshot** supplied 22 paths. Each row covers every combination of start, intermediate and return values. The fixture set the status directly, so these checks do not establish which transitions a live pool permits.

| Policy | Start | Intermediate status | Return | Paths |
|---|---:|---|---:|---:|
| Active | 0, 1 | 2, 4, 5 | 0, 1 | 12 |
| I2 (`AdminOnIce`) | 2 | 0, 1, 3, 4, 5 | 2 | 5 |
| I3 (`BackstopOnIce`) | 3 | 0, 1, 2, 4, 5 | 3 | 5 |

**All 22 paths passed.** For the same Active Guard and identical terms, starting at 0 or 1 produced the same quote ID. The Guard checked status at execution.

1. At the intermediate status, the Guard returned `#13 PoolStatusNotAllowed` before submitting to the pool. The debt and balances stayed unchanged.
2. The fixture copied the state and cancelled the same quote in one branch. The cancelled branch returned `#8 Cancelled` both before and after the return. In the other branch the original quote settled before expiry and cleared the debt.
3. One ledger past expiry, a separate open copy returned `#6 Expired`. Cancelled and settled quotes still returned `#8` and `#7 AlreadySettled` respectively.

The earlier cancellation at 3 and return to 1 was complete and was not repeated.

## Migration recovery

The offline application used disposable records. The main sequence imported historical and Strict inventory, reconciled it, admitted one synthetic Active issuer, stopped it and rolled back to read-only service. **29 lifecycle checks and 48 interruption or rejection checks passed.** The nine archive checks include repeated reads of the same selected receipts. These counts describe different assertions.

- **Lost replies.** Two processes competed at one revision. One advanced. Each of two mock attempts reached its callback once. An exit between the request write and journal commit stopped further work. Recovery went directly to draining. One outcome was settled and the other failed. Cancellation and expiry alone left the uncertain attempt pending until its original hash was reconciled.
- **Partial handoff.** A separate branch stopped after the first callback. Missing or swapped observations blocked recovery. With exact fixture evidence, one request was settled and the other was rejected before handoff. Neither was resent. All three domains ended retired, with no pending attempts or live offers.
- **Restored state.** An older journal and checkpoint agreed internally and showed an obsolete issuing state. A separate retirement record blocked the stale application. A separately held review record also stopped a matching old application and operator backup. Missing or conflicting recovery evidence kept the service paused. Only a verified retired view could be restored for normal reads.

The independent records occupied separate local directories on one host. Their survival was a test condition. The fixture cannot determine the latest revision if every copy is lost or rewound together. The release service was unchanged.

## Position cleanup

A local copy of V2.1 at status 0 supplied six loans of one test USDC each, with four test XLM collateral apiece. In one branch the proceeds account repaid all six loans for 6.0000077 test USDC. In another, one historical and one Active settlement had already cleared two loans. The account repaid only the four remaining debts for 4.0000055 test USDC. Each direct repayment required separate payer authorization in the VM.

Each branch withdrew collateral six times. All six borrowers finished with zero debt asset and no collateral, supply or liability shares. The branches shared a starting fixture. The amounts reflect those copied rates and ledger times. These local six-loan cases do not measure live costs or liquidity.

## Controlled Testnet evidence

The following 26 December trials used **Controlled Active** on a separate Testnet pool outside Blend V2.1.

### No cancellation

The first quote was authorized at 0. The pool moved to 3 at [L6458279](RESULTS.md#isolated-testnet-pools) and a **simulation** at L6458280 returned `#13 PoolStatusNotAllowed`. The pool returned to 1 at [L6458283](RESULTS.md#isolated-testnet-pools). The original quote then settled at [L6458287](RESULTS.md#isolated-testnet-pools).

On another loan, the dealer authorized at 1. The pool moved to 0 at [L6458299](RESULTS.md#isolated-testnet-pools) and the quote settled at [L6458303](RESULTS.md#isolated-testnet-pools). The timing of both authorizations comes from the research records. The public transactions show the authorizations used at settlement.

### Cancellation at 3, return to 0 or 1

Both runs used the same Guard and separate loans. Only the linked transactions were finalized. The other ledger numbers identify RPC simulations.

| Step | Return to 0 | Return to 1 |
|---|---|---|
| Original quote passed at 0 | L6458974 | L6460038 |
| Pool moved to 3 | [L6458978](RESULTS.md#isolated-testnet-pools) | [L6460041](RESULTS.md#isolated-testnet-pools) |
| Original returned `#13` | L6458979 | L6460043 |
| Dealer cancelled at 3 | [L6458981](RESULTS.md#isolated-testnet-pools) | [L6460045](RESULTS.md#isolated-testnet-pools) |
| Cancelled quote returned `#8` at 3 | L6458982 | L6460046 |
| Pool returned to an allowed status | [L6458985](RESULTS.md#isolated-testnet-pools) | [L6460049](RESULTS.md#isolated-testnet-pools) |
| Cancelled quote returned `#8`, control passed | L6458987 | L6460052 |
| Control settled for 1.0000004 test USDC | [L6458991](RESULTS.md#isolated-testnet-pools) | [L6460055](RESULTS.md#isolated-testnet-pools) |

At each paired comparison the debt was open. The quotes differed only by nonce and had separate authorizations. Public records show cancellation and settlement. They cannot establish the unused authorization or the simulated refusals by themselves.

**Return to 0.** At L6458987 there were 132 ledgers until expiry at L6459119. The 225-ledger scan from L6458895 through expiry found only the control close. An earlier local replay changed a copy of L6458987 to status 1. The actual status was 0.

**Return to 1.** The later run recorded `update_status()` returning 1 at L6460049. The paired simulation at L6460052 preceded expiry by 164 ledgers. At L6460081 the cancelled quote still returned `#8` and the settled control returned `#7`. The scan covered L6459940–L6460082 and ended before L6460216, so there is no post-expiry Testnet observation for this run.

## Remaining gaps

The earlier market instance settled at status 1. The isolated candidate settled at status 0. No single V2.1-layout Testnet instance exercised both statuses in this selection. The evidence contains no V2.1-layout Testnet execution for I2 or I3 and no finalized Frozen refusal. The broader sequence of ten transitions and five included policy failures remains outside the [completed study](TESTNET-PLAN.md#completed-scope). A status refusal observed in simulation remains simulation evidence.
