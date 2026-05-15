from sys import exit
from bitcoin.core.script import *

from lib.utils import *
from lib.config import (my_private_key, my_public_key, my_address,
                    faucet_address, network_type)
from Q1 import send_from_P2PKH_transaction


######################################################################
# TODO: Complete the scriptPubKey implementation for Exercise 2

first_half = 12345
second_half = 12343   # Adjusted so solution exists (same parity)

Q2a_txout_scriptPubKey = [
    OP_2DUP,
    OP_ADD,
    first_half,
    OP_EQUALVERIFY,
    OP_SUB,
    second_half,
    OP_EQUAL
]
######################################################################

if __name__ == '__main__':
    amount_to_send = 0.0005
    txid_to_spend = 'd48878d081df99a69944b5e01fab6989ff0ac79050a7068c03f3c3242b6e5487'
    utxo_index = 0

    response = send_from_P2PKH_transaction(
        amount_to_send, txid_to_spend, utxo_index,
        Q2a_txout_scriptPubKey, my_private_key, network_type)
    print(response.status_code, response.reason)
    print(response.text)