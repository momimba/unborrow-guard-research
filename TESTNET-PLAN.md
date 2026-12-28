# Isolated Testnet study

[Research brief](Unborrow-Guard-Research.pdf) &nbsp;&nbsp; [Repeat results](RESULTS.md#repeat-01) &nbsp;&nbsp; [Evidence index](EVIDENCE-INDEX.md)

## Study design

The minimal study asked whether one application could change the Guard that issues quotes on an open loan and still read either generation’s receipts after rollback. Two sequential loans used the same owner-controlled pool. The pool had four reserves in Blend V2.1 order. XLM at index 0 and USDC at index 3 were enabled. The middle reserves were disabled. Fixed prices and a synthetic backstop limited the test to controlled conditions.

The historical Guard closed the control loan. On the continuity loan, the application stopped historical issuance, reconciled two offers and started a fresh Active request. The study required one session recovery, a second settlement, cancellation of the unused Active offer, retirement of both issuers, a cold restart and full withdrawal of liquidity.

## First attempt

These **18 earlier transactions** provide context. The first 13 created and configured the isolated environment. The next two funded the pool and opened a loan. The last three closed the position directly after the historical offer expired. All amounts and fees refer to Stellar Testnet.

| Order | Action | Public record | Fee in test XLM |
|---:|---|---|---:|
| 1 | Create test support | [L6488515](https://horizon-testnet.stellar.org/transactions/95a8121e2431afaad32823697b7e7a9e132a56e3e35b4b740c998277a90be170) | 0.0048311 |
| 2 | Create isolated pool | [L6488518](https://horizon-testnet.stellar.org/transactions/0987894cc332a2ac9f61f3eeb9504f07a4a5f71de299faf9a58512ac5d716fcc) | 0.0092574 |
| 3 | Queue XLM | [L6488520](https://horizon-testnet.stellar.org/transactions/df94579fb3102d008c86cce9b193483914c1c0f9a1d7cd59ab023cc0fb10d35c) | 0.1014846 |
| 4 | Set XLM | [L6488522](https://horizon-testnet.stellar.org/transactions/7cecf70f03278456d848357811e18fff9f615406e99eae38ebe8638277f2406d) | 0.1029646 |
| 5 | Queue wETH | [L6488524](https://horizon-testnet.stellar.org/transactions/2973320002c56a9714a6b8c959cfee853f8fa8aba45e4b2e95fbff7196bd54e2) | 0.0720175 |
| 6 | Set wETH | [L6488527](https://horizon-testnet.stellar.org/transactions/b87ef82874c4d4404b1424fcf4ae2cee6c30e41aed0781f75a14557f09b13298) | 0.0941564 |
| 7 | Queue wBTC | [L6488529](https://horizon-testnet.stellar.org/transactions/e30e5e88dd187f1b4acdac39b37ff060c45479a66c62c19c22d209ca4bb66dd7) | 0.0720175 |
| 8 | Set wBTC | [L6488531](https://horizon-testnet.stellar.org/transactions/9a7c621f6eb12cb63dc9fafc52b2a26fa80e29ef5885c71ecd15c91c083cd24b) | 0.0941583 |
| 9 | Queue USDC | [L6488533](https://horizon-testnet.stellar.org/transactions/bb626fc62ef6eb49a1465729e1586b85a21a19883be8d7e638e3b32074b2c9df) | 0.0720175 |
| 10 | Set USDC | [L6488536](https://horizon-testnet.stellar.org/transactions/a15c82ade32c57604b695c375d8c6e8961303120d281dbd860e26267ffff59e6) | 0.0941600 |
| 11 | Create Historical | [L6488538](https://horizon-testnet.stellar.org/transactions/03f137d975d5b4b89455333f7c4148d83211c778e2ba36e1b28fdbc49485591f) | 0.1792420 |
| 12 | Create Active candidate | [L6488540](https://horizon-testnet.stellar.org/transactions/f348a3c8b0494ed0e5c2b2550241cd532762e3701439a70630a2d6ff856143b6) | 0.4757270 |
| 13 | Activate pool | [L6488542](https://horizon-testnet.stellar.org/transactions/14b69806b71c1a892ca81e6ebf92338b5967eda9f25a81b3150a9104534d3127) | 0.0004131 |
| 14 | Supply liquidity | [L6488546](https://horizon-testnet.stellar.org/transactions/b8cfaaf3911d5f7413d1670aea6767a920a4cde555a5442b8f384f6a7864b6ef) | 0.0879663 |
| 15 | Open first loan | [L6488550](https://horizon-testnet.stellar.org/transactions/e6781eee93c19da6a19b3eb5fb79c71a806e147cc0b210d899837bd0997c0223) | 0.0962998 |
| 16 | Repay directly | [L6488810](https://horizon-testnet.stellar.org/transactions/b71bedd8c4262f6b7ca049d79dfdd9961108e00066e385948ffb7371cfce9bd3) | 0.0019559 |
| 17 | Withdraw collateral | [L6488813](https://horizon-testnet.stellar.org/transactions/2c884e87e090059773d5c80904dcbf92a1636398bb13a52fd09469b296c1af36) | 0.0013062 |
| 18 | Redeem liquidity | [L6488816](https://horizon-testnet.stellar.org/transactions/dc065733da818ff0a993f54b89b9eb349b756bdb9970ad5a8938c2ca243fbc70) | 0.0013256 |

The application accepted the wallet approval but stopped the proposed Guard settlement before dispatch. The hash remained absent at L6488709, after the last eligible ledger L6488706. It generated no fee or receipt. Direct repayment used 1.0000003 test USDC. The provider received 8.0000003 and all 4 XLM of collateral returned. The earlier run cost 1.5613008 test XLM.

## Fee diagnosis

**Local reconstruction.** The application recorded a resource mismatch. The original follow-up RPC response was unavailable. A focused protocol 30 replay reproduced the original transaction hash. With unchanged footprint and byte counts, the modeled resource minimum moved from 621,127 stroops at L6488553 to 621,015 one ledger later and 621,129 two ledgers later. The two-stroop shortfall is reproducible. The exact original mismatch remains unknown.

The repeat reserved 10,000 stroops (0.001 test XLM) within each limit before approval and checked the resources again before dispatch. The local replay passed with the reserve and refused nine out-of-bounds cases. The application never changed a signed transaction.

| Settlement | First estimate | Rechecked minimum | Unused resource margin |
|---|---:|---:|---:|
| Historical | 705,577 | 705,583 | 9,994 |
| Active | 743,336 | 743,249 | 10,087 |

The figures in this table are **logged resource estimates in stroops**. The historical minimum rose by six. The charged fees appear in the [transaction table](RESULTS.md#repeat-01). A transient RPC simulation error near the provider exit produced no additional withdrawal.

## Completed scope

REPEAT-01 reused all 13 setup transactions. Its ten transactions cost 0.2821749 test XLM. The 28 distinct transactions across both attempts cost 1.8434757 in total. The new offers carried fresh terms. The earlier expired offer stayed separate. No previous transaction or approval was reused as a new outcome.

The broader proposed study of ten pool transitions, five possible included policy refusals and a second Active issuer was outside the minimal run. Those questions remain open. No further experiment, deployment or issuance is authorized by this package.
