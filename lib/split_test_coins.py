from bitcoin import SelectParams
from bitcoin.core import CMutableTransaction, x
from bitcoin.core.script import CScript, SignatureHash, SIGHASH_ALL
from bitcoin.core.scripteval import VerifyScript, SCRIPT_VERIFY_P2SH

from bitcoin.wallet import CBitcoinSecret, P2PKHBitcoinAddress

from config import (my_private_key, my_public_key, my_address,
                    faucet_address, network_type)

from utils import create_txin, create_txout, broadcast_transaction


def split_coins(amount_to_send, txid_to_spend, utxo_index, n, network):
    # Use the passed variables correctly
    txin_scriptPubKey = my_address.to_scriptPubKey()
    txin = create_txin(txid_to_spend, utxo_index)
    txout_scriptPubKey = my_address.to_scriptPubKey()
    txout = create_txout(amount_to_send / n, txout_scriptPubKey)

    tx = CMutableTransaction([txin], [txout] * n)

    sighash = SignatureHash(txin_scriptPubKey, tx, 0, SIGHASH_ALL)

    txin.scriptSig = CScript([
        my_private_key.sign(sighash) + bytes([SIGHASH_ALL]),
        my_public_key
    ])

    VerifyScript(txin.scriptSig, txin_scriptPubKey,
                 tx, 0, (SCRIPT_VERIFY_P2SH,))

    response = broadcast_transaction(tx, network)
    print(response.status_code, response.reason)
    print(response.text)

if __name__ == '__main__':
    SelectParams('testnet')

    amount_to_send = 0.0017      # safe (leave fee room)
    txid_to_spend = 'd48878d081df99a69944b5e01fab6989ff0ac79050a7068c03f3c3242b6e5487'
    utxo_index = 0
    n = 5                        # reduced for safety

    split_coins(amount_to_send, txid_to_spend, utxo_index, n, network_type)
