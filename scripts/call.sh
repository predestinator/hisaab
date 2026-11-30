#!/usr/bin/env bash
# usage: NET=local|onyx scripts/call.sh <key> <Func> [args...]
# Signs a call to the hisaab realm with a throwaway key from .gnokey.
set -euo pipefail
cd "$(dirname "$0")/.."
source .wallet.env
PKG="gno.land/r/g1vclc6nsjpmwvs2g4karww26ws6hdfze6qz83f7/hisaab/v1"
if [ "${NET:-local}" = onyx ]; then
  REMOTE=https://rpc.onyx.testnets.gno.land:443; CHAIN=onyx-1
else
  REMOTE=127.0.0.1:26657; CHAIN=dev
fi
key=$1; fn=$2; shift 2
args=()
for a in "$@"; do args+=(-args "$a"); done
echo "$GNOKEY_PASSWORD" | gnokey maketx call -pkgpath "$PKG" -func "$fn" "${args[@]}" \
  -gas-fee 50000ugnot -gas-wanted 30000000 -max-deposit 2000000ugnot \
  -broadcast -chainid "$CHAIN" -remote "$REMOTE" \
  -insecure-password-stdin -home .gnokey "$key"
