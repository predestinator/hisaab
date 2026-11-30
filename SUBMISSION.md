# Hisaab: submission notes

## Short description

Hisaab is a shared IOU ledger (udhaar khata) realm on gno.land. One address records that another owes it money; the debtor confirms or disputes; either side logs repayments, and a debtor's "I paid" only counts once the creditor accepts it. gnoweb pages show each person's balance (owed to you, you owe, net, per person), a pair view, and every entry with its history and one-click action links. It never holds coins, it only keeps the record both sides agreed to.

## One-liner

A shared udhaar khata on gno.land: record who owes whom, the other side confirms, repayments are logged until it is settled.

## Track

Gno.land realm / dApp (Gnome Tavern Hackathon)

## Links

- Demo video: https://youtu.be/0v3ARcUa3UU
- Repo: https://github.com/predestinator/hisaab
- Live realm (onyx-1 testnet): https://onyx.testnets.gno.land/r/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7/hisaab/v1
- Example person page: https://onyx.testnets.gno.land/r/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7/hisaab/v1:addr/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7
- Example pair page: https://onyx.testnets.gno.land/r/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7/hisaab/v1:pair/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7/g1r5v0d73x7umwfx2kefvu90hmzrrthjnjrxhpm5
- Source on chain: https://onyx.testnets.gno.land/r/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7/hisaab/v1$source
- Code: https://github.com/predestinator/hisaab
- Demo video: demo/hisaab-demo.mp4 in the repo (upload to YouTube before submitting)

## Deployment

- Chain: onyx-1, RPC https://rpc.onyx.testnets.gno.land:443
- Package path: `gno.land/r/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7/hisaab/v1`
- Deploy tx (addpkg): `q3+8wiIndMP/Hvx7UIGFsgIn2+ATJzbMmByrCvi2iFA=` at height 1515327
- An earlier build sits at `.../hisaab` (deploy tx `sOpg2RS6Aow4IM9W3rkxGhsCDL9bBZbGhIhtLdxDS/0=`). `v1` is the current one, with the tighter table layout.

## Testnet transactions on v1

| Call | Signer | Tx hash |
|---|---|---|
| Record Priya owes ₹1,200 "Dinner at Martin's Corner" | Ravi | `NsQZfjT7cgE5jTXSyoayinxkg1TgTx6yVwiceyqiX/0=` |
| Confirm #1 | Priya | `kV+ANubRZHS91hQf8n99EtEW9HwlzXbDXFP4g/y/MxE=` |
| Record Ravi owes ₹450 "Cab to Panjim" | Amit | `jc6u+bKLnQyeCvfnwf72uHSk7wBzsr0WUzalQvvfcjw=` |
| Confirm #2 | Ravi | `kowWuqo49UWJ1r1vP9wPRPHYQJfjL0cf66kGrm6RDrI=` |
| Settle #1 ₹500 (claim) | Priya | `eZTvG6mBn/P3Zlg3G+U2DRqMJ16WJa1CQyrTWDCfhzA=` |
| AcceptPayment #1 | Ravi | `4qhkigDX6GGxx5qqTRUOijDLwry6gvRV7XHaDRjP9Ok=` |
| Record Amit owes ₹99.50 "Chai and vada pav" | Ravi | `GVbdc1lXngs+PhA/lqHAh/KyNFZtM6irYK/4yPA0E6Q=` |
| Dispute #3 "That was my treat" | Amit | `yRvzweG7Nnj7brr0SfdDZEyaPB95r7WHszw9QBhssuo=` |
| Settle #2 ₹450 (claim) | Ravi | `TwXsapA9r+ZtcELvZ3bv93dAgVCYvpLfMN64hUApBZ8=` |
| Record Priya owes ₹2,500 "Concert tickets, Sunburn" | Ravi | `REXUXj1tnrJMdGKFAASGxQyOW6xtvb4+69Wn4bOJ8Tg=` |
| Confirm #4 | Priya | `RzOWyTOrUn42/N9L+qgu76a/OrE2mkNtBMkn2zgehso=` |
| AcceptPayment #2 | Amit | `GSIQ6aXrD8i62iKE2Uazr3FlsmFXGikBdaBfoYbsA1E=` |

Accounts: Ravi `g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7`, Priya `g1r5v0d73x7umwfx2kefvu90hmzrrthjnjrxhpm5`, Amit `g1r659fg4tx0raddujl282j7jgqglc3f5g68s5va` (throwaway testnet keys).

## What was built during the event

Everything in this repo: the realm, tests, pages, deploy and demo, all written from 30 Nov 2026.

## Tech

Gno realm (`gno 0.9`, toolchain v1.8.0-rc.1), `p/nt/avl/v0`, `p/nt/ufmt/v0`, `p/moul/txlink/v0`. 14 `gno test` tests.
