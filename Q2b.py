from sys import exit
from bitcoin.core.script import *

from lib.utils import *
from lib.config import (my_private_key, my_public_key, my_address,
                    faucet_address, network_type)
from Q1 import P2PKH_scriptPubKey
from Q2a import Q2a_txout_scriptPubKey


######################################################################
amount_to_send = 0.0004
txid_to_spend = 'd48878d081df99a69944b5e01fab6989ff0ac79050a7068c03f3c3242b6e5487'
utxo_index = 0
######################################################################

txin_scriptPubKey = Q2a_txout_scriptPubKey

# Correct solution for first_half=12345, second_half=12343
x = 12344
y = 1

txin_scriptSig = [x, y]

txout_scriptPubKey = P2PKH_scriptPubKey(faucet_address)

response = send_from_custom_transaction(
    amount_to_send, txid_to_spend, utxo_index,
    txin_scriptPubKey, txin_scriptSig, txout_scriptPubKey, network_type)
print(response.status_code, response.reason)
print(response.text)