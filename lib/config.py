from bitcoin import SelectParams
from bitcoin.base58 import decode
from bitcoin.core import x
from bitcoin.wallet import CBitcoinAddress, CBitcoinSecret, P2PKHBitcoinAddress


SelectParams('testnet')

faucet_address = CBitcoinAddress('mohjSavDdQYHRYXcS3uS6ttaHP8amyvX78')

network_type = 'btc-test3'


######################################################################
# Questions 1-3
my_private_key = CBitcoinSecret(
    'cVPUyDsi5NZemmKwEHhzKfBaq4gkSJmc16KJsFTyookoU8VRwgka')

my_public_key = my_private_key.pub
my_address = P2PKHBitcoinAddress.from_pubkey(my_public_key)
######################################################################


######################################################################
# Question 4 - BTC Testnet3
alice_secret_key_BTC = CBitcoinSecret(
    'cRtn4BR16iHkpgDu3ebiSb1fhhE2VCnSccYs6cUVbJvsdVvKPm7e')

bob_secret_key_BTC = CBitcoinSecret(
    'cP5HCZTXwduztfUo6rCYQ1wF72fzBMPYbxcd82vazKSBD5vswTNp')

alice_public_key_BTC = alice_secret_key_BTC.pub
alice_address_BTC = P2PKHBitcoinAddress.from_pubkey(alice_public_key_BTC)

bob_public_key_BTC = bob_secret_key_BTC.pub
bob_address_BTC = P2PKHBitcoinAddress.from_pubkey(bob_public_key_BTC)
######################################################################


######################################################################
# Question 4 - BCY Testnet (DUMMY KEYS - IMPORTANT)
from bitcoin.core import x

alice_secret_key_BCY = CBitcoinSecret.from_secret_bytes(x('0000000000000000000000000000000000000000000000000000000000000001'))
bob_secret_key_BCY = CBitcoinSecret.from_secret_bytes(x('0000000000000000000000000000000000000000000000000000000000000002'))

alice_public_key_BCY = alice_secret_key_BCY.pub
alice_address_BCY = P2PKHBitcoinAddress.from_pubkey(alice_public_key_BCY)

bob_public_key_BCY = bob_secret_key_BCY.pub
bob_address_BCY = P2PKHBitcoinAddress.from_pubkey(bob_public_key_BCY)
######################################################################


if __name__ == "__main__":
    print("My Address     :", my_address)
    print("Alice BTC Addr :", alice_address_BTC)
    print("Bob BTC Addr   :", bob_address_BTC)