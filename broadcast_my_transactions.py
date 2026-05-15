"""
Run this script from inside your "Starter Code" folder:
    python broadcast_my_transactions.py

It will try to broadcast your Q1, Q2a, and Q3a transactions
through multiple different APIs until one works.
"""

import requests, sys, json

# ── Your signed raw transactions ─────────────────────────────────────────────
Q1_hex = (
    "010000000187546e2b24c3f3038c06a75090c70aff8969ab1fe0b54499a699df8"
    "1d07888d4000000006a473044022045738df74dbceed869e9cde3228646b614f31"
    "3850def01cfe0bec611ecd19ccf0220216cc22b075450f25579c5de065696df714"
    "0b6231943bbd7b5c4dd17ef550517012103b91dd84b77a7774367f6b0ac37752b8"
    "b9b1cf08ae131b1cd6e932be111acc224ffffffff01d3d40200000000001976a914"
    "59cada50314c829e19f5a7786f8ee0d4987f429d88ac00000000"
)
Q2a_hex = (
    "010000000187546e2b24c3f3038c06a75090c70aff8969ab1fe0b54499a699df8"
    "1d07888d4000000006b4830450221008f87bde3449266cd69da6dedabd5de6b02a"
    "1de989fd04730a9617f794ff5f978022074e7466d2e57835e7c7e224811c5a0b12"
    "d38425b0cc7aa482a3f80783b6b08a4012103b91dd84b77a7774367f6b0ac37752"
    "b8b9b1cf08ae131b1cd6e932be111acc224ffffffff01d3d40200000000000b6e93"
    "02393088940237308700000000"
)
Q3a_hex = (
    "010000000187546e2b24c3f3038c06a75090c70aff8969ab1fe0b54499a699df8"
    "1d07888d4000000006b483045022100c0c249c06d8911cdea6a3202e86944e0eb4"
    "3eaff9b56cb8ea73f3114801f8bcb02204ac3c8d737c591033e63c200f2760ec64"
    "7b5d2a46594cad05fb8b59f32a31007012103b91dd84b77a7774367f6b0ac37752"
    "b8b9b1cf08ae131b1cd6e932be111acc224ffffffff01d3d40200000000008c2103"
    "b91dd84b77a7774367f6b0ac37752b8b9b1cf08ae131b1cd6e932be111acc224ad"
    "5121034c2b1c731f91ce21f61af032da947e00121f4a492b56628e3444579b64e4"
    "794c21027a5b04c7cbadf3460320052a98c60f2b20d7f663fb34d2a0268daa47ae"
    "b1871621031dd3821235047a63a62f03a44d051b5487732e14e3cf9ade7f5fbeba"
    "fa0118fe53ae00000000"
)

TXNS = [
    ("Q1  (P2PKH — sends coins to faucet)", Q1_hex),
    ("Q2a (equation lock script)",          Q2a_hex),
    ("Q3a (multisig lock script)",          Q3a_hex),
]

# ── Broadcast endpoints to try in order ──────────────────────────────────────
def try_broadcast(hex_tx):
    attempts = [
        # mempool.space testnet
        lambda h: requests.post(
            "https://mempool.space/testnet/api/tx",
            data=h,
            headers={"Content-Type": "text/plain"},
            timeout=15,
        ),
        # blockstream testnet
        lambda h: requests.post(
            "https://blockstream.info/testnet/api/tx",
            data=h,
            headers={"Content-Type": "text/plain"},
            timeout=15,
        ),
        # bitaps testnet
        lambda h: requests.post(
            "https://tbtc.bitaps.com/broadcast",
            data=h,
            headers={"Content-Type": "text/plain"},
            timeout=15,
        ),
        # chain.so testnet
        lambda h: requests.post(
            "https://chain.so/api/v2/send_tx/BTCTEST",
            json={"tx_hex": h},
            timeout=15,
        ),
        # blockchair testnet
        lambda h: requests.post(
            "https://api.blockchair.com/bitcoin/testnet/push/transaction",
            data={"data": h},
            timeout=15,
        ),
    ]

    names = ["mempool.space", "blockstream.info", "bitaps.com", "chain.so", "blockchair.com"]

    for name, fn in zip(names, attempts):
        try:
            r = fn(hex_tx)
            print(f"    [{name}] HTTP {r.status_code}: {r.text[:120]}")
            if r.status_code in (200, 201):
                # Extract txid from response
                txt = r.text.strip().strip('"')
                if len(txt) == 64 and all(c in "0123456789abcdef" for c in txt):
                    return txt          # plain txid
                try:
                    d = r.json()
                    for key in ("txid", "tx_ref", "data", "result"):
                        if key in d:
                            val = d[key]
                            if isinstance(val, dict):
                                val = val.get("txid") or val.get("hash", "")
                            if val and len(str(val)) == 64:
                                return str(val)
                except Exception:
                    pass
                return txt              # return whatever came back
        except requests.exceptions.ConnectionError:
            print(f"    [{name}] Connection refused / blocked")
        except Exception as e:
            print(f"    [{name}] Error: {e}")

    return None

# ── Main ─────────────────────────────────────────────────────────────────────
print()
print("=" * 68)
print("BROADCASTING YOUR BITCOIN TESTNET TRANSACTIONS")
print("=" * 68)
print()
print("NOTE: Q1, Q2a, Q3a all spend the same source UTXO.")
print("Only ONE will be accepted as confirmed. The others will")
print("appear in the mempool but eventually be dropped as double-spends.")
print("That is fine — you need the txids, not the confirmations.")
print()

results = {}

for label, hex_tx in TXNS:
    print(f"Broadcasting {label}...")
    txid = try_broadcast(hex_tx)
    if txid:
        print(f"  ✅  SUCCESS  txid = {txid}")
        results[label] = txid
    else:
        print(f"  ❌  All endpoints failed for {label}")
        results[label] = "FAILED"
    print()

print("=" * 68)
print("RESULTS — paste these into docs/transactions.py")
print("=" * 68)
for label, txid in results.items():
    print(f"  {label}")
    print(f"    txid: {txid}")
    print()