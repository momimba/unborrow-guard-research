# Results matrix

[Overview](README.md) &nbsp;&nbsp; [Guard identifiers](GUARDS.md) &nbsp;&nbsp; [Study design](TESTNET-PLAN.md) &nbsp;&nbsp; [Prior RFQs](#28-december-rfqs) &nbsp;&nbsp; [V2 legacy](#v2-legacy)

## Completed and open work

| Area | Completed | Open or limited |
|---|---|---|
| Isolated Stellar Testnet | Two loans closed on separate Guard generations. Ten transactions finalized on one V2.1-layout pool at status 0. | The pool used a fixed-price oracle, synthetic backstop and controlled accounts. |
| Migration and rollback | Application records show one session recovery, two retirements and a read-only restart. All 39 Testnet receipts remained readable by both keys. | No contract reversal, live release migration or independent multi-host recovery was tested. |
| Post-expiry check | All ten transactions matched RPC, closed ledgers and Horizon. The final snapshot at L6489551 confirmed zero open positions and no unexplained units. | The scan covers four accounts and four instances over a bounded interval. |
| Status policy | The Active candidate settled at 0 here and at 1 on an earlier market instance. All 27 local status cases and 22 local recovery paths passed. | I2, I3, Frozen, forced transitions and included Guard policy refusals remain open on the V2.1 layout. |
| Earlier controlled pools | Two cancellations at 3 and replacement settlements after return to 0 or 1 finalized. | Different reserve layout. Refusals were simulated. The return-to-1 scan ended before expiry. |
| Prior RFQs | All 15 rounds used historical H21. The Proofs update reused receipts. | One operator controlled both dealers. Independent price discovery remains untested. |
| Evidence | [103 public transaction references](TRANSACTIONS.csv) reconcile across the three selections. | Some [earlier source artifacts](PROVENANCE.md#evidence-inventory) remain missing. |

## REPEAT-01

**Stellar Testnet, 28 December 2026.** The isolated pool reused the [earlier setup](TESTNET-PLAN.md#first-attempt). Its two new settlements and two cancellations produced four receipts. Six other transactions funded the study, opened the two loans and returned the remaining assets.

| Step | Finalized operation | Public record | Fee in test XLM |
|---:|---|---|---:|
| 1 | Supply liquidity | [L6489175](https://horizon-testnet.stellar.org/transactions/6ff2c8b9b6bc9b3c00217f77d9e698bf0832569424d22b7f2b76bd78b8c4869d) | 0.0090228 |
| 2 | Open control loan | [L6489179](https://horizon-testnet.stellar.org/transactions/c005006954b96bb193602cee547a65094913648190011846b378d9541fb8cc9d) | 0.0175895 |
| 5 | Historical settlement | [L6489187](https://horizon-testnet.stellar.org/transactions/6368a74e0aa2e1d7332a31fa6e114263e993b8f745e5e72972e43a68c6f3fc6f) | 0.0613188 |
| 6 | Withdraw residual XLM | [L6489190](https://horizon-testnet.stellar.org/transactions/c28e69916faa3069a2a894ecf9382cf869809397d58ce5639988328a94b85e09) | 0.0012778 |
| 7 | Open continuity loan | [L6489193](https://horizon-testnet.stellar.org/transactions/e0b43d90aeeba843f6d463e4d39e7b7462ad5696e5da6791cad87939cf74c62b) | 0.0175894 |
| 11 | Historical cancellation | [L6489204](https://horizon-testnet.stellar.org/transactions/189bc72b303a4883a95b14a58099c04e3882379f151ef3efe47e59259e155b56) | 0.0539884 |
| 16 | Active settlement | [L6489369](https://horizon-testnet.stellar.org/transactions/234ec6fb19fc82cae01f031874c76bb9a164ba98f2d7af44b0893c10fd6dbd3f) | 0.0645986 |
| 17 | Active cancellation | [L6489373](https://horizon-testnet.stellar.org/transactions/6f64c2f382b13b1047cab0e1065bf184a4fa52c20cadaca144a121dda1eef451) | 0.0542147 |
| 18 | Withdraw residual XLM | [L6489377](https://horizon-testnet.stellar.org/transactions/ebb8d9daaaed38d254441e7df2bd56ead0484cca75d46d9770b155db9e88078e) | 0.0012778 |
| 19 | Redeem liquidity | [L6489390](https://horizon-testnet.stellar.org/transactions/3eb9ff7d6ed73024370e19f100f85812d632bbd3fa6d6fcc9d85ca57febd1c2d) | 0.0012971 |

Steps follow the 19 manual approvals in the repeat. Nine approvals were off-chain, covering three requests, five offers and one recovery. Gross bids totaled **0.3378148 test XLM** within the 2.05 limit. Actual fees totaled **0.2821749 test XLM**. The [first attempt and fee analysis](TESTNET-PLAN.md#fee-diagnosis) explain why no settlement from that attempt is included here.

### Four Guard receipts

| Issuer | Receipt | Ledger | Paid USDC | Refund USDC | Dealer XLM |
|---|---|---:|---:|---:|---:|
| Historical v1 | Settled | 6489187 | 1.0000001 | 0.0049999 | 2.5012345 |
| Historical v1 | Cancelled | 6489204 | — | — | — |
| Active v3 | Settled | 6489369 | 1.0000003 | 0.0049997 | 2.5012345 |
| Active v3 | Cancelled | 6489373 | — | — | — |

Each loan used 4.0000000 XLM of collateral and paid out 1.0000000 test USDC. The dealer transferred the 1.0050000 USDC cap each time and received the unused amount back. After each settlement the borrower separately withdrew 1.4987655 XLM. A fifth offer expired on the historical Guard. It generated no receipt.

### Post-expiry verification

At [L6489551](https://horizon-testnet.stellar.org/ledgers/6489551), 15:23:36 UTC, the latest offer boundary L6489513 was 38 ledgers behind the tip. The [archived observation](POST-EXPIRY.json) extends the prior 575-ledger check through L6489396 by 155 linked ledgers. The full L6488822–L6489551 interval contained only the ten expected transactions involving the four monitored accounts or four isolated contracts. No additional approval or transaction was needed.

The two settlement and two cancellation entries matched their original last-modified ledgers. The expired offer had no entry. Code, configuration, reserve order, balances and account sequences agreed with the completed run. The pool remained at 0. All borrower positions, supplier shares and reserve debt shares were zero.

| Test USDC reconciliation | Amount |
|---|---:|
| Two net repayments | 2.0000004 |
| Less principal | 2.0000000 |
| Provider deposit and redemption | 8.0000000 each |
| Cash left in the pool | 0.0000004 |
| Debt-share conversion | 0.0000002 |
| Supply rounding | 0.0000002 |
| Backstop credit and unexplained amount | 0.0000000 each |

One token unit is 0.0000001. The provider redeemed all 79,999,997 share units. The residual cash is fully accounted for. The two dealer payouts totaled 5.0024690 XLM and the two separate withdrawals returned 2.9975310 XLM.

**Application evidence.** The [handoff](TRANSITIONS.md#isolated-v21-handoff) preserved the open loan and both Active offers through one recovery. Both issuing addresses stayed retired after restart. The rollback affected the application only. Active `{0,1}` remains a research candidate.

## Local and simulated evidence

The offline adapter passed 104 checks using mock approvals. Its four synthetic receipts never enter the Testnet inventory. In this separate fixture, repayments totaled 2.0000002 test USDC, the provider received 8.0000001 and one unit remained. Earlier fixtures include [29 lifecycle checks and 48 interruptions or rejections](TRANSITIONS.md#migration-recovery). Counts overlap in purpose and use different inputs.

The earlier cross-market rehearsal covered ten transitions, eight closes, five expected status refusals and 220 session cases. Its Direct and Sandbox work belongs to V2 legacy.

## Four-reserve provisioning

**Read-only Testnet.** At L6487035 on 28 December 2026, the XLM, wETH, wBTC and USDC token identities matched the saved V2.1 order. All four token instances and the four code entries for the pool, test support contract and both Guard builds were live. The code bytes matched the archived hashes. This observation establishes code availability at that ledger. The isolated deployment is documented [separately](TESTNET-PLAN.md#first-attempt).

**Local Soroban VM.** A fresh in-memory pool accepted four queue-and-set pairs during Setup (6). The pool returned indices 0, 1, 2 and 3 in order. XLM and USDC were enabled. The middle two reserves were disabled because the test oracle prices only XLM and USDC. Both Guard constructors selected USDC index 3. The pool reached status 0. This verifies the layout with synthetic support and mocked permissions.

**Supplier exit.** The fixture supplied 8 test USDC and made two sequential draws of 1 each. Direct repayments totaled 2.0000004. The supplier withdrew 8.0000003 and 0.0000001 remained in the pool. Borrower positions and supplier shares were empty. Neither draw used a Guard settlement.

**Accounting check.** A separate calculation using the archived reserve rules reproduced all three amounts. The second draw rounded up to 1.0000001 of opening debt. Accrued interest contributed three units to the supplier and the backstop credit rounded to zero. This explains the single unit left in this fixture. The isolated Testnet study used its own observed rates and balances.

## V2.1 status policy

**Local Soroban VM, 28 December.** All 27 cases matched expectations. The nine Active results came from the existing V2.1 regression. The 18 new cases used the same [candidate WASM](GUARDS.md#executables) in separate I2 and I3 instances on a V2.1 snapshot.

| Policy | Expected to allow | Observed settlement | Observed `#13` refusal |
|---|---|---|---|
| Active | 0, 1 | 0, 1 | 2, 3, 4, 5, 6, 7, 4294967295 |
| I2 (`AdminOnIce`) | 2 | 2 | 0, 1, 3, 4, 5, 6, 7, 4294967295 |
| I3 (`BackstopOnIce`) | 3 | 3 | 0, 1, 2, 4, 5, 6, 7, 4294967295 |

Four cases settled locally and 23 returned `#13 PoolStatusNotAllowed`. **All three policies refused both Frozen values (4 and 5)**, Setup (6) and the unknown values tested (7 and 4294967295). Refusals left the quote open with no writes or events.

The earlier I2 and I3 fixtures used debt index 1. Their results agreed with the V2.1 tests at index 3. See the [22 local recovery paths](TRANSITIONS.md#local-recovery-checks) for cancellation and expiry.

## Earlier finalized Testnet transactions

The 30 earlier selected settlements comprise 19 on Blend V2.1 (17 historical H21 and two candidate A21), six in isolated pools and five on legacy V2. Adding the two REPEAT-01 closes gives 32 across the full selection. Each guarded repayment comes from a `QuoteSettled` event. Ledger links open public Stellar Testnet records. A finalized transaction can succeed or fail.

### Blend V2.1

| Case | Guard | Public record | Test USDC repaid |
|---|---|---|---:|
| Deployed V2.1 | H21 | Close [L6425671](https://horizon-testnet.stellar.org/transactions/9a44508721b19635d84092cf68414671d6a1df1d279a952bee7a7551a3ac9fe5) | 9.0003207 |
| Filmed V2.1 RFQ on 26 December | H21 | Close [L6457170](https://horizon-testnet.stellar.org/transactions/69bef9f2790e9b7e06f3f00eae9aaf90273141bf3efea6d371207067a45c15ae) | 1.0000035 |
| Active on V2.1 at status 1 | A21 | Close [L6456684](https://horizon-testnet.stellar.org/transactions/ff7c5f358efa3c0ecf93643b76ffeaa50274580bf9a4971832205b638a968971) | 1.0000003 |
| Two offers on V2.1 at status 1 | A21 | Close [L6457742](https://horizon-testnet.stellar.org/transactions/d31ec8a115e4fa7845fab3d2f910b79a51a4006c42a0ffd786aee35d3ddabce4), unused offer cancelled [L6457746](https://horizon-testnet.stellar.org/transactions/5994f9c356e8d8ca57f1c82481d45b8e6ae9421aeefc2c3f541d5031af47a97a) | 1.0000010 |

### 28 December RFQs

All 15 rounds used **H21** (`blend-v21-close-v1`), the historical V2.1 Guard. The application observed pool status 1. H21 did not enforce Active. Both quotes passed authorization checks in separate RPC simulations at the same ledger in each round. Only the selected quote settled. The other dealer cancelled the unused quote on Testnet.

| Round | Loan, test USDC | Repaid, test USDC | Simulation ledger | Close | Cancellation |
|---:|---:|---:|---:|---|---|
| 1 | 0.5 | 0.5000004 | L6483867 | [L6483877](https://horizon-testnet.stellar.org/transactions/01f24b7657ce7116eb8ba6d5649d88a974057d91212bb0a212c062210ca428b3) | [L6483881](https://horizon-testnet.stellar.org/transactions/a859022d1d424a30b5117a7101a16bd4fe731bfce003558afaa9b0d49434788c) |
| 2 | 1.25 | 1.2500011 | L6483912 | [L6483917](https://horizon-testnet.stellar.org/transactions/2f3bcf03fab3ae8cf34effe9587dc20397edbf70ae1cd97c6ca6ad415a42dac0) | [L6483921](https://horizon-testnet.stellar.org/transactions/0a70786156f179ea2b340a86b947d8d17ab37045a40bc1cf8586e7e025d5a847) |
| 3 | 0.875 | 0.8750011 | L6483963 | [L6483966](https://horizon-testnet.stellar.org/transactions/07ac4fa6d0d58b5e5c7135ddbcb67ddac52650281dadfc597c41c9618c20cd9d) | [L6483970](https://horizon-testnet.stellar.org/transactions/541e128bdc3b44636b70f992382bf6bf9576e24a0300783bff7c649d41704aa8) |
| 4 | 100 | 100.0000398 | L6484074 | [L6484077](https://horizon-testnet.stellar.org/transactions/e3bab5b96378961a8b9529ac68d58fa4399f344239373909ef9baeb59be0545f) | [L6484080](https://horizon-testnet.stellar.org/transactions/7c4d8bdc0bda2e252b0c11d23930d18ea52ea8f1e7a2fc4d8e2aba8349e95c58) |
| 5 | 85 | 85.0000338 | L6484100 | [L6484103](https://horizon-testnet.stellar.org/transactions/b72b994552c83e9c8ec758288218701bcfb624184c6efd47c347d76dd1f87c5e) | [L6484107](https://horizon-testnet.stellar.org/transactions/c153f712f3663e73c02d138057a5978a90c32707a63325c2833de079ca8b129f) |
| 6 | 115 | 115.0000556 | L6484126 | [L6484129](https://horizon-testnet.stellar.org/transactions/4ac6cb85c3c3ed8b256d60e3d50ece7849a2554f036a67dc13ae77ed45a31b03) | [L6484132](https://horizon-testnet.stellar.org/transactions/a7d7d11d648f75af83b1b33ff161086b327834a8f40a9cdbf6fe21467e37230a) |
| 7 | 90 | 90.0000333 | L6484148 | [L6484151](https://horizon-testnet.stellar.org/transactions/7335949613d9eb06811044530ba2ec726a6bf687fa7353c9047e01a74b79eb7e) | [L6484154](https://horizon-testnet.stellar.org/transactions/f647b56b898de139d42646eaa0572b6146576f5c32976653b34c37888f062f5f) |
| 8 | 102.5 | 102.5000496 | L6484171 | [L6484177](https://horizon-testnet.stellar.org/transactions/6fa20f18a0404bfb1b6a6561a036c620e804ac2dbde872e1b9d18c6aaee8cc78) | [L6484181](https://horizon-testnet.stellar.org/transactions/aede2e05bf1b9be3adc0870624591e00bd22ddcba64d68bec669f519f093df70) |
| 9 | 75 | 75.0000299 | L6484197 | [L6484200](https://horizon-testnet.stellar.org/transactions/fb60fe70ae5e27d9cfb99c180dd0b8fd301615415d3457aa7ce210e28ac488af) | [L6484203](https://horizon-testnet.stellar.org/transactions/eb3576e8d950dc8c2971446f81b65bd648899e76cdb0555357fa74183cefdec8) |
| 10 | 120 | 120.0000512 | L6484221 | [L6484225](https://horizon-testnet.stellar.org/transactions/3f2afe103eb616c0e0f784acbd34ca994739f2db29012069dc29b3a79d520c09) | [L6484228](https://horizon-testnet.stellar.org/transactions/3077edb8665aa2d00676b472b91ce40670ffd5d21f67d9f260c7e64a00aaeb6f) |
| 11 | 95 | 95.0000405 | L6484246 | [L6484249](https://horizon-testnet.stellar.org/transactions/ba7dc3290a77bfaa009c603e7e9061c19d831ce55cc0d4b4e40c8ae53e7e6bc1) | [L6484253](https://horizon-testnet.stellar.org/transactions/f82aaf240af9fe1b67deba4f8c4bc76a66387cc290d894d12735a1854d9ab2d0) |
| 12 | 80 | 80.0000319 | L6484269 | [L6484272](https://horizon-testnet.stellar.org/transactions/35af89504ead67dc8d47d264925a177723ed90975eb8367a9ef8c8ea0abfa31e) | [L6484275](https://horizon-testnet.stellar.org/transactions/6d93bd2807f0b62aaf2338cf33966d6c27f93bbabf6944893c69d4f490ba6cff) |
| 13 | 110 | 110.0000439 | L6484291 | [L6484294](https://horizon-testnet.stellar.org/transactions/8198ec0c368c77d4bb32b38a3e086d0cbe4296936260a314ec1e2d5690edbe4d) | [L6484297](https://horizon-testnet.stellar.org/transactions/d01c1a8681af9f6141377f89e099342ed73b99061e95bc8e2b1e0171b6dff5bd) |
| 14 | 97.5 | 97.5000360 | L6484313 | [L6484316](https://horizon-testnet.stellar.org/transactions/2e65ef2e0d1277c1adc68dce9bf7d2f91bb9cc489c3321ecb81508b7b5d64682) | [L6484319](https://horizon-testnet.stellar.org/transactions/2ffab38cdd977c86b4d7506f24f0ba33fac5d24b676395d7d8c0d70fe1915acd) |
| 15 | 105 | 105.0000418 | L6484335 | [L6484338](https://horizon-testnet.stellar.org/transactions/1c7d64c16926b40926ec94e62b0488f967276efa250d7da4f9553c2783828134) | [L6484396](https://horizon-testnet.stellar.org/transactions/63acde00a880c8ccb9c51e95f4b1b8d1f0e2add8ac0db8ced64d4f84a73d97b4) |

The loans totaled **1,177.6250000 test USDC**. Repayments including accrual totaled **1,177.6254899**. Each loan ended with zero debt and zero remaining collateral after withdrawal. The final state read at L6484424 recorded 15 settled and 15 cancelled quotes.

One operator controlled both dealers. The lower collateral request won each round, with eight wins for one dealer and seven for the other. The full study recorded 60 finalized transactions. These tables select only the 30 Guard outcomes from those rounds. Nine setup transactions, four earlier reference closes and one attempt stopped before submission are excluded from that count.

### Isolated Testnet pools

The return to 1 after cancellation is complete. The quote comparison at L6460052 was simulated. The replacement settled on Testnet at L6460055.

| Case | Guard | Public record | Test USDC repaid |
|---|---|---|---:|
| Isolated On Ice, historical | H | Status 3 [L6367100](https://horizon-testnet.stellar.org/transactions/88fb05ac2a3aaa4c337c39aa9d086e8422a7a7558bdb92a281236ed228718eda), close [L6367102](https://horizon-testnet.stellar.org/transactions/94a516bde21ac5945f799d6462b294a2886beca18d1bbfb214542c286cd8a930) | 100.0000009 |
| Backstop On Ice with policy `{3}` | I3 | Status 3 [L6456061](https://horizon-testnet.stellar.org/transactions/569467200ff42f1415fd8925e462512a8d5f21a0c2a0ce2370c880359f3902c3), close [L6456067](https://horizon-testnet.stellar.org/transactions/6aaf6a9588969cf90294a8dd16a50bcb785978eee61b8bc22c6d1d08892ad6c0) | 1.0000001 |
| 0 → 3 → 1, no cancellation | Controlled Active | To 3 [L6458279](https://horizon-testnet.stellar.org/transactions/2f97948f26fe8e8620a7f3369d0ad8a88605dfa055eb537d2104d627b382c306), to 1 [L6458283](https://horizon-testnet.stellar.org/transactions/5454fc63883434980d7c55577443cedb35dcb39b9d8d99d97d1d40f1ab773f4d), original quote closed [L6458287](https://horizon-testnet.stellar.org/transactions/d0e446b8323164ad5bdbf2b46840d976d60f75c97e88034f5e90066d7fe43ed7) | 1.0000001 |
| 1 → 0, no cancellation | Controlled Active | To 0 [L6458299](https://horizon-testnet.stellar.org/transactions/0be141b06503d085a6e8991f70e65927ef691600001fd6ca36b2189bfe95e198), original quote closed [L6458303](https://horizon-testnet.stellar.org/transactions/6d4597f543d4fd8187248cb07c3746d4900c1f9e9c04202fa6bc6cf526e48b20) | 1.0000002 |
| 0 → 3 → 0, with cancellation | Controlled Active | To 3 [L6458978](https://horizon-testnet.stellar.org/transactions/3ad839aab430af9ae6337ff2d8f1b060e1520335c6b261f0bfd54c6675d519b3), cancel [L6458981](https://horizon-testnet.stellar.org/transactions/09ce056b0391acc896de81e962bb8262913b15d8a75b6f9abc5c0b31729e8263), to 0 [L6458985](https://horizon-testnet.stellar.org/transactions/8dc03a63a807f50a320ceb9db78242969c0a634681fb61caad379ea33949bb0a), new quote closed [L6458991](https://horizon-testnet.stellar.org/transactions/918be8eb26e8bb311e5a554f46b135972629aa0ea468aa82fcbfb403c07132f8) | 1.0000004 |
| 0 → 3 → 1, with cancellation | Controlled Active | To 3 [L6460041](https://horizon-testnet.stellar.org/transactions/3b5b904b0c055ddbeee19b4d4ed73fb9a2c8a014415ef330afad497df70b8c0b), cancel [L6460045](https://horizon-testnet.stellar.org/transactions/c46fffb9bfea4cf2ccfab51a3ae6df5ae1c412f4fac0028b4d2bb8ff34b6ce45), to 1 [L6460049](https://horizon-testnet.stellar.org/transactions/dc2ee1272b785e44c4e8d5f6544e0bb5ac37a5b09747b8b494aaa6407b7bbf67), new quote closed [L6460055](https://horizon-testnet.stellar.org/transactions/b421fa5462b6c5240549bc3a4592d64eaa9a4175b3cd2381dc57b9f013f80fef) | 1.0000004 |

## Checks without a finalized transaction

| Evidence | Case | Observation |
|---|---|---|
| Testnet RPC simulations | Historical isolated pool | A flash loan and a new borrow passed at 0 and returned `#1206 InvalidPoolStatus` at 3. A direct withdrawal returned `#1205` at both statuses. The dealer-funded close at L6367102 was finalized. Other liquidity sources were outside this test. |
| Testnet RPC simulations | 26 December preparation | The 65 estimates included pool status, storage and market operations. Those estimates did not change ledger state. |
| Testnet RPC simulation | No cancellation, L6458280 | At 3, Active returned `#13 PoolStatusNotAllowed` before calling the pool to settle. |
| Testnet RPC simulations | Before and after cancellation at 3 | The same quote returned `#13` at L6458979 and `#8 Cancelled` at L6458982. |
| Testnet RPC simulations | Back at 0, L6458987 | The old quote returned `#8`. The control passed on the same ledger, before expiry and with the debt open. |
| Testnet RPC simulations | Back at 1, L6460052 | The cancelled quote returned `#8` and the replacement passed. Only the replacement settled, at L6460055. |
| Local Soroban VM | Cancellation, simulated return to 1 | On a modified copy of L6458987, the old quote returned `#8` and the control passed. The actual Testnet status was 0. |
| Local Soroban VM | 26 December alternative RFQ offers | Both offers passed independently against the same starting state per market, at L6457705 for legacy V2 and L6457734 for V2.1. |
| Local Soroban VM | [Policy comparison](GUARDS.md#local-policy-comparison) | The strict build and `AdminOnIce {2}` have local coverage only in this evidence. |
| Local application replay | Historical V2 close at L6438057 | In the settlement candidate, a valid receipt remained settled when a later balance check was unavailable or disagreed. Invalid proof stayed unconfirmed. The combined candidate repeated this check against the same receipt. |

## V2 legacy

These earlier V2 records are preserved for comparison. No V2 fixture was run in the current study.

| Case | Guard | Public record | Test USDC repaid |
|---|---|---|---:|
| Historical settlement control | H2 | Close [L6349060](https://horizon-testnet.stellar.org/transactions/35759fa97e48c2c448643d5f9ca5bc748bd00756166ce9c7b2fa1098f2f29872) | 100.0000384 |
| V2 Legacy, retained proof | H2 | Close [L6351607](https://horizon-testnet.stellar.org/transactions/cd2f9e0f7d5afdac978cdd8bc6cdf0ad14966519db496d614ea0ada5ae05d8df) | 100.0000248 |
| V2, source of the local settlement replay | H2 | Close [L6438057](https://horizon-testnet.stellar.org/transactions/4fe3cdfe48c69f4cc6a49cd0a527a847e46e543f0328955b41faba0221899708) | 10.0000519 |
| Active on V2 at status 0 | A2 | Close [L6456555](https://horizon-testnet.stellar.org/transactions/9dd191c6f253caf93a721dedfb9a3d73d19b196ec1682bbcc7700073576faec0) | 1.0000005 |
| Two offers on V2 at status 0 | A2 | Close [L6457709](https://horizon-testnet.stellar.org/transactions/42a3d7f5501d318abec350ec00dfb32ae225d0cb66e784d99eed4a7379936f61), unused offer cancelled [L6457713](https://horizon-testnet.stellar.org/transactions/23ed4f723eefb72127f0d0d37d4a21433681aa0f2752740d10f3d1145e7dba67) | 1.0000012 |

**Historical V2 rejection tests.** Five deliberately invalid closes were included in Testnet ledgers. Missing borrower authorization at [L6349050 FAILED](https://horizon-testnet.stellar.org/transactions/5a465f7a5593a57f35b7a32ed0c93d9bfe1022c150eea9938c03ebe7d305a151), missing dealer authorization at [L6349051 FAILED](https://horizon-testnet.stellar.org/transactions/037024973d387f1faf3568b97d6f153e0147cdceaa249e9f7a56ac83880acc19) and an impossible payout at [L6349052 FAILED](https://horizon-testnet.stellar.org/transactions/957c207ce2a80337b200660d0af6e91c16642b0201088f9f330c1073962c63cb) left the position unchanged. After cancellation at [L6349053](https://horizon-testnet.stellar.org/transactions/bf1e81053ce2865acc63178f19fa2dfc01255071a470c2d8357960dff3b65a23), the cancelled quote failed at [L6349054 FAILED](https://horizon-testnet.stellar.org/transactions/3d60a26a49a1cdc9bacc176b402198fce6c1f22401ffcd6b0bd34716339d88e4). A replay of the successful control close failed at [L6349061 FAILED](https://horizon-testnet.stellar.org/transactions/73fc9360a33332f6575dcb7f3eee4b666f3f6c544da21731d2223d17775cd477). All five used H2. The controlled Active refusals were simulated.

**Failed withdrawal.** After the first A2 settlement, a separate V2 collateral withdrawal hit a resource limit at [L6456557 FAILED](https://horizon-testnet.stellar.org/transactions/0ac4a5659b7f9262bf886d94d1ab6869dec1ca81368d52ddd84d023bc744906a). The withdrawal succeeded on retry at [L6456675](https://horizon-testnet.stellar.org/transactions/7ff880d32153cd6e74ee7f0bcfa4965c8ae1d586f197021d057cce04b8ac33c9). The debt stayed closed.

**26 December Active trials on V2 and V2.1.** Each request for quotes (RFQ) used preset prices and controlled accounts. A different dealer won in each market. Each winning offer requested 0.02 test XLM less than the alternative. The trials demonstrate selection and settlement, without establishing independent price discovery.
