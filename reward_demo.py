#!/usr/bin/env python3
"""Demo: distributor sends 1,000 DIGP (test) loyalty reward to a user account."""
import json, urllib.request
from stellar_sdk import Keypair, Server, TransactionBuilder, Network, Asset
server = Server("https://horizon-testnet.stellar.org")
s = json.load(open(".secrets.local.json"))
issuer = Keypair.from_secret(s["issuer_secret"])
distributor = Keypair.from_secret(s["distributor_secret"])
asset = Asset("DIGP", issuer.public_key)
user = Keypair.random()
print("user_pub", user.public_key)
req = urllib.request.Request(f"https://friendbot.stellar.org/?addr={user.public_key}", headers={"User-Agent":"Mozilla/5.0"})
print("friendbot_user_tx", json.loads(urllib.request.urlopen(req, timeout=60).read())["hash"])
acct = server.load_account(user.public_key)
tx = (TransactionBuilder(acct, Network.TESTNET_NETWORK_PASSPHRASE, base_fee=100)
      .append_change_trust_op(asset=asset).set_timeout(60).build())
tx.sign(user); print("user_trustline_tx", server.submit_transaction(tx)["hash"])
acct = server.load_account(distributor.public_key)
tx = (TransactionBuilder(acct, Network.TESTNET_NETWORK_PASSPHRASE, base_fee=100)
      .append_payment_op(destination=user.public_key, asset=asset, amount="1000")
      .add_text_memo("DIGPAYMINE loyalty reward").set_timeout(60).build())
tx.sign(distributor); print("reward_tx", server.submit_transaction(tx)["hash"])
a = server.accounts().account_id(user.public_key).call()
print("user_balances", [(b.get("asset_code","XLM"), b["balance"]) for b in a["balances"]])
s["user_secret"] = user.secret
json.dump(s, open(".secrets.local.json","w"))
