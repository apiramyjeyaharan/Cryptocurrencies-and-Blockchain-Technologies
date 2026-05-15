from bitcoin.core.script import *

######################################################################
def coinExchangeScript(public_key_sender, public_key_recipient, hash_of_secret):
    return [
        OP_IF,
            OP_HASH160,
            hash_of_secret,
            OP_EQUALVERIFY,
            public_key_recipient,
            OP_CHECKSIG,
        OP_ELSE,
            OP_2,
            public_key_sender,
            public_key_recipient,
            OP_2,
            OP_CHECKMULTISIG,
        OP_ENDIF
    ]


def coinExchangeScriptSig1(sig_recipient, secret):
    return [sig_recipient, secret, OP_TRUE]


def coinExchangeScriptSig2(sig_sender, sig_recipient):
    return [OP_0, sig_sender, sig_recipient, OP_FALSE]
######################################################################


######################################################################
alice_txid_to_spend     = "d48878d081df99a69944b5e01fab6989ff0ac79050a7068c03f3c3242b6e5487"
alice_utxo_index        = 0
alice_amount_to_send    = 0.001

bob_txid_to_spend       = "0000000000000000000000000000000000000000000000000000000000000000"
bob_utxo_index          = 0
bob_amount_to_send      = 0.001

btc_test3_chain_height  = 1579945
bcy_test_chain_height   = 2548698

alice_locktime = 5
bob_locktime = 3
tx_fee = 0.0001

broadcast_transactions = False
alice_redeems = False
######################################################################