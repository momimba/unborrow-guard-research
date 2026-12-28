# Unborrow Guard Research: Settlement, Compatibility and Recovery

Blend V2.1 on Stellar Testnet, 28 December 2026

**Can an application switch Guards on an open loan and still verify the original receipts after rollback?**

21 settlements, 18 cancellations, 39 receipts across four Guard addresses.

All 39 receipts remained readable. The historical Guard closed the first loan. The application then retired that issuer, recovered a session on the second loan and settled through the Active `{0,1}` research candidate. Both issuers stayed retired after a cold restart. The application kept both receipt readers available. The contracts remained on Testnet.

[Read the technical brief](Unborrow-Guard-Research.pdf), [inspect the ten transactions](RESULTS.md#repeat-01) or [compare Guard versions](GUARDS.md).

<picture>
  <source media="(max-width: 700px)" srcset="evidence-coverage-mobile.svg">
  <img src="evidence-coverage.svg" alt="The register covers 103 selected Testnet transactions. Four of the ten repeat transactions produced receipts, bringing the V2.1 total from 35 to 39.">
</picture>

## What finalized

The owner-controlled pool used XLM at reserve index 0 and USDC at index 3. Ten transactions finalized at pool status 0. Two settlements and two cancellations produced four receipts. A fifth offer expired without a receipt. The other six transactions covered funding, draws and withdrawals. The [first attempt](TESTNET-PLAN.md#first-attempt) ended in direct repayment. The repeat reused the environment created by its 13 setup transactions.

The [final read](POST-EXPIRY.json) at ledger 6,489,551 came 38 ledgers after the latest offer boundary. The scan covered 730 linked ledgers and found no unexpected activity involving the monitored accounts or contracts. Debt, collateral and supplier shares were zero. Debt conversion and supply rounding explain the 0.0000004 test USDC left in the pool.

## What the evidence supports

The [settlement diagram](settlement.svg) separates the atomic close from the later withdrawal. The [generation timeline](guard-generations.svg) shows when the application stopped issuing quotes on each Guard. Session recovery and read-only rollback were application checks. The [local fixtures](RESULTS.md#v21-status-policy) cover additional statuses. Their simulated receipts are excluded from the Testnet count.

Controlled accounts, fixed prices and synthetic backstop support limit these findings. Independent dealer pricing and production safety remain unverified. Active remains a research candidate.

## Verify the evidence

Run from this folder with Python 3.9 or later. The first command works offline. The optional second command reads Stellar Testnet Horizon.

```sh
python3 -B verify.py
python3 -B verify.py --online
```

Expect 103 distinct [transaction references](TRANSACTIONS.csv), including six documented historical failures, and 39 V2.1 receipts. The [evidence index](EVIDENCE-INDEX.md) explains the counts. [Verification limits](PROVENANCE.md#independent-checks) include missing historical artifacts and possible Testnet resets.

The standalone research package is licensed under [Apache 2.0](LICENSE). See [NOTICE](NOTICE) for scope and attribution.
