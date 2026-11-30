# Hisaab (Gnome Tavern Hackathon) status

Updated 30 Nov 2026, ~09:25 IST. Deadline 18 Dec 2026 06:30 IST (01:00 UTC).

## Done

- Realm `hisaab` written in Gno (toolchain v1.8.0-rc.1, same version onyx-1 runs): record / confirm / dispute / settle (creditor final, debtor = claim) / accept / reject / cancel; per-address, per-pair and per-entry gnoweb pages with action links. No coins held.
- Tests: `gno test -v ./hisaab` -> 14/14 PASS (amount parsing/formatting, permissions, claims, partial settle, netting, crossing calls with SetRealm, render pages).
- Verified locally on gnodev, then deployed to testnet.
- Testnet: onyx-1, funded via the official "Faucet for AI Agents" (https://faucet-agent.onyx.testnets.gno.land/fund, listed on status.onyx.testnets.gno.land; no login or captcha). The web faucet at faucet.gno.land needs hCaptcha, so it was not used.
  - Live: https://onyx.testnets.gno.land/r/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7/hisaab/v1
  - Deploy tx `q3+8wiIndMP/Hvx7UIGFsgIn2+ATJzbMmByrCvi2iFA=` (height 1515327)
  - 12 real txs on v1 (record, confirm, dispute, settle, accept), hashes in SUBMISSION.md
  - An older first build is at `.../hisaab` (same code, older table layout). v1 is the one to submit.
- Demo video: `demo/hisaab-demo.mp4` (2:00, 1280x720, captions, silent track). Built from headless screenshots of the live testnet pages plus two live txs.
- README.md (plain tone) and SUBMISSION.md (short description, links, tx hashes).
- Repo: https://github.com/predestinator/hisaab (PRIVATE), commit 8688d2c on main.

## Keys

Three throwaway testnet keys (labelled Ravi, Priya and Amit in the demo) live in `.gnokey/`. Their mnemonics and keyring password are only in `.wallet.env` (mode 600, gitignored). Testnet GNOT only.

## What Sahil needs to do

1. Say OK to make `predestinator/hisaab` public. The hackathon needs a public repo.
2. Upload `demo/hisaab-demo.mp4` to YouTube (unlisted is fine), or approve uploading it, so there is a video link.
3. DoraHacks submission at https://dorahacks.io/hackathon/gnome-tavern/detail (a browser step; needs his DoraHacks login). Use SUBMISSION.md for the text. Fields: name Hisaab, repo URL, deployment link above, video link.
