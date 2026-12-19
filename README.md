# Fewer wallets. Twice the reach?
[Vireo Research](https://vireo2.github.io/poidh-signal/) for [poidh #1619](https://poidh.xyz/base/bounty/1619), 19 December 2026. AI-assisted analysis. No assumption that the author of an entry controls the submitting wallet. No financial or identity inference.

## Reproduce the frozen figures
Python 3.11+ standard library. Run from repository root.

    python3 summarize.py
    git diff --exit-code docs/stats.json
    python3 -m http.server 8000 -d docs

Open http://localhost:8000. The HTML commentary is for this frozen edition. JS draws from stats.json. To verify responsive views using Chrome and Node 24, install playwright@1.66.1 with npm install --no-save --ignore-scripts and run node capture.cjs http://localhost:8000/ og. Screenshots go to output/playwright. The OG card uses the same figures with presentation adjustments.

## Re-extract from live records in a clean copy
Run python3 fetch.py then python3 extract.py then python3 summarize.py. Requires curl. The public [indexer](https://indexer.poidh.xyz/openapi/doc) changes over time. Remove the local raw cache before refreshing. Compare old/new ledgers by chain and frontend claim ID. New data needs a fresh review of text hits and new editorial copy. The archived ledger intentionally omits raw prose and addresses. A truncated SHA-256 of each lowercase address is a stable join key, not anonymization. Public data remains subject to source rights.

Sources are /api/v1/claims, /api/v1/bounties and /api/v1/transactions, paged by offset in 100s. All returned chains included. Timestamps come exclusively from claim created events. The 39 missing Base IDs are 5275–5310 and 5312–5314. There were no missing bounty joins in the dated 2026 slice. Non-atomic pages and later acceptance changes can affect live comparisons.

## Ledger and decisions
utc is the creation time. chain, claim and bounty are indexer identifiers. wallet and creator are pseudonyms of the respective issuers. All other fields are binary. accepted uses isAccepted. keyword and brief apply the [prior winning vocabulary](https://poidh.xyz/base/bounty/1550?claim=9740) to claim and bounty respectively. github is a domain substring. tool is language of assistance, not proof of a human. disclosure is a narrow reviewed attribution signal. See the exact regular expressions in extract.py.

The review excluded Base 9143 for explicit human involvement and 9616, 9624, 9631, 9632, 9636, 9672, 9690, 9740, 9820, 10954 for quoted examples or aggregate research language. Self-reports can be fictional or false. No model or machine cadence score is used. There is no independently verified count of autonomous actions here.

Within each calendar slice, prior counts entries after the earliest 2026 disclosure by that address, even on a different chain. people counts distinct such wallets, never distinct individuals. reach counts unique (chain, bounty), creators counts unique issuer addresses reached. new counts first observed wallet–creator pairs in 2026 among follow-ups. quiet counts follow-ups without keyword hits. wins counts accepted follow-ups. Compare UTC days 1–18 of November and December to avoid partial days. The sensitivity chart always uses all active bounties in the original slice as denominator, even after removing the December leader. Active means receiving at least one dated claim. Addresses selected using December data are for retrospective sensitivity only. We measure observed participation, not causal growth.

The nine public submissions available during design were reviewed for context. This project's primary question is unique bounty and organizer reach under removal of the December leader. Repeated entries cannot increase distinct reach within one bounty.
