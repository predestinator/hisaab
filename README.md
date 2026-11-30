# Hisaab

Hisaab is a shared IOU ledger (an udhaar khata) written as a Gno realm and running on the gno.land testnet.

You record that someone owes you money. They confirm it or dispute it. Either of you can log repayments until the debt is settled. Each person gets a page with what they are owed, what they owe and the net, worked out per person.

It only keeps the record. It never holds, locks or moves coins, and amounts are plain rupees.

**Live on onyx-1:** https://onyx.testnets.gno.land/r/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7/hisaab/v1

**Demo video (2 min):** https://youtu.be/0v3ARcUa3UU

![A person's khata page on the testnet](docs/khata-page.png)

## Why

Lending small amounts to friends and family is normal in India. What goes wrong is the memory part: one side forgets, the other remembers a different number. A shared notes app does not help because either side can edit it. Hisaab gives both people one record that only changes when the right person signs for it.

## How an entry moves

```
Record (creditor) ──> pending ──Confirm (debtor)──> confirmed ──Settle...──> settled
                         │                              │
                  Dispute (debtor)              Cancel (creditor waives the rest)
                         v                              v
                     disputed ──Cancel──> cancelled  cancelled
```

- **Pending** entries do not count toward anyone's balance. The debtor has to agree first.
- **Confirmed** entries count until they are paid off.
- **Settle** from the creditor is final ("I got the money").
- **Settle** from the debtor is a claim ("I paid you"). It shows up on the creditor's page and only counts once they accept it. The creditor can reject it with a reason.
- The creditor can **Cancel** at any time: withdraw a pending or disputed entry, or waive what is left of a confirmed one. The debtor can never cancel a debt.

Every change is written to the entry's history with a timestamp.

## Functions

All write functions take the caller from the realm context (`cur.Previous().Address()`), so nobody can act on behalf of another address.

| Function | Who | What it does |
|---|---|---|
| `Record(debtor, amount, note) uint64` | anyone | Says `debtor` owes you `amount`. Returns the entry id. |
| `Confirm(id)` | debtor | Agrees with a pending entry. |
| `Dispute(id, reason)` | debtor | Rejects a pending entry, with a reason. |
| `Settle(id, amount)` | either side | Logs a repayment on a confirmed entry. |
| `AcceptPayment(id)` | creditor | Accepts the debtor's payment claim. |
| `RejectPayment(id, reason)` | creditor | Rejects it. |
| `Cancel(id)` | creditor | Withdraws the entry or waives the rest. |

Read-only helpers for other realms and clients: `NetOf(addr)`, `PairBalance(a, b)`, `EntryCount()`.

Amounts accept `500`, `1,200`, `99.50`, `₹250` or `Rs. 40`. They are stored as integer paise, so there is no floating point anywhere. Notes are capped at 140 characters.

## Pages

| Path | Shows |
|---|---|
| `/r/.../hisaab/v1` | Totals, how it works, latest 15 entries |
| `/r/.../hisaab/v1:addr/<g1...>` | One person: owed to you, you owe, net, a per-person table, things waiting on you with Confirm/Dispute/Accept/Reject links, all entries |
| `/r/.../hisaab/v1:pair/<g1...>/<g1...>` | Everything between two people and who owes whom |
| `/r/.../hisaab/v1:entry/<id>` | One entry with its status, what is left, action links and history |

Action links open gnoweb's function form with the id filled in, so you can sign with Adena or copy the `gnokey` command.

## Try it on the testnet

You need a key with a little testnet GNOT (https://faucet.gno.land, chain `onyx-1`).

```sh
PKG=gno.land/r/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7/hisaab/v1
RPC=https://rpc.onyx.testnets.gno.land:443

# say a friend owes you 300 rupees
gnokey maketx call -pkgpath $PKG -func Record \
  -args g1yourfriendsaddress... -args "300" -args "lunch" \
  -gas-fee 50000ugnot -gas-wanted 30000000 -broadcast \
  -chainid onyx-1 -remote $RPC yourkey

# your friend confirms entry 5
gnokey maketx call -pkgpath $PKG -func Confirm -args 5 \
  -gas-fee 50000ugnot -gas-wanted 30000000 -broadcast \
  -chainid onyx-1 -remote $RPC friendskey
```

Then open `https://onyx.testnets.gno.land/r/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7/hisaab/v1:addr/<your address>`.

A call uses roughly 6 to 9 million gas. At the testnet floor price (1 ugnot per 1,000 gas) that is under 0.01 GNOT; the `-gas-fee` above leaves headroom. Recording a new entry also locks a storage deposit of about 0.7 GNOT.

## Run it locally

Needs the gno toolchain (`gno`, `gnodev`) from https://github.com/gnolang/gno. This was built and tested against `v1.8.0-rc.1`, the version onyx-1 runs.

```sh
cd hisaab
gno test -v .      # 14 tests
gnodev .           # serves the realm at http://127.0.0.1:8888
```

`scripts/call.sh` is a small wrapper used for the demo: `NET=local scripts/call.sh <key> <Func> [args...]` signs a call against gnodev, `NET=onyx` against the testnet.

## Layout

```
hisaab/
  hisaab.gno         exported functions (thin wrappers that read the caller)
  ledger.gno         entries, rules, balances
  amount.gno         rupee parsing and ₹1,23,456.50 formatting
  render.gno         gnoweb pages
  *_test.gno         tests
  gnomod.toml
demo/                demo video and the scripts that made it
scripts/call.sh      gnokey helper
```

## Design notes

- **No custody.** Hisaab never touches coins. Real repayments happen over UPI or cash; the realm records that both sides agree they happened.
- **Consent first.** Nothing counts against you until you confirm it. A debtor's "I paid" is a claim until the creditor accepts it. This keeps either side from rewriting the record alone.
- **Rules are separate from caller lookup.** `ledger.gno` takes the caller as a plain argument, which keeps the rules easy to test. `hisaab.gno` is the only place that reads the realm context.
- **Balances are computed, not stored.** Per-person and pair balances are summed from confirmed entries when a page renders, so they cannot drift from the entries.
- Uses `p/nt/avl/v0`, `p/nt/ufmt/v0` and `p/moul/txlink/v0`, all part of the onyx package set.

## Limits

- One currency (INR). Amounts up to ₹1,000 crore per entry.
- No group splits yet. A group dinner is one entry per person.
- Addresses show as `g1abcd…wxyz`. Linking to registered gno.land usernames would make pages friendlier.

## Demo

`demo/hisaab-demo.mp4` (2 minutes) walks through the live testnet pages and two real transactions.

The three accounts in the demo are throwaway testnet keys, labelled in the video as:

- Ravi: `g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7` (also the deployer)
- Priya: `g1r5v0d73x7umwfx2kefvu90hmzrrthjnjrxhpm5`
- Amit: `g1r659fg4tx0raddujl282j7jgqglc3f5g68s5va`

Built for the Gnome Tavern Hackathon on DoraHacks.
