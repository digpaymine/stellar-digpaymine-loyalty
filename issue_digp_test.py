#!/usr/bin/env python3
"""DIGPAYMINE Loyalty Points - Stellar TESTNET demo token (DIGP test).

Testnet only. No real value. Not the production DIGP token.
Creates issuer + distributor, funds via Friendbot, sets trustline,
issues 100,000,000 DIGP (test) to distributor, prints tx hashes.
"""
import json, urllib.request
from stellar_sdk import Keypair, Server, TransactionBuilder, Network, Asset

HORIZON = "https://horizon-testnet.stellar.org"
server = Server(HORIZON)

def friendbot(pub):
    url = f"https://friendbot.stellar.org/?addr={pub}"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())["hash"]

import os
if os.path.exists(".secrets.local.json"):
    s = json.load(open(".secrets.local.json"))
    issuer = Keypair.from_secret(s["issuer_secret"])
    distributor = Keypair.from_secret(s["distributor_secret"])
else:
    issuer = Keypair.random()
    distributor = Keypair.random()
    with open(".secrets.local.json","w") as f:
        json.dump({"issuer_secret": issuer.secret, "distributor_secret": distributor.secret}, f)
print("issuer_pub", issuer.public_key)
print("distributor_pub", distributor.public_key)
print("friendbot_issuer_tx", friendbot(issuer.public_key))
print("friendbot_distributor_tx", friendbot(distributor.public_key))

asset = Asset("DIGP", issuer.public_key)

# 1) distributor trustline
acct = server.load_account(distributor.public_key)
tx = (TransactionBuilder(acct, Network.TESTNET_NETWORK_PASSPHRASE, base_fee=100)
      .append_change_trust_op(asset=asset, limit="100000000")
      .set_timeout(60).build())
tx.sign(distributor)
print("trustline_tx", server.submit_transaction(tx)["hash"])

# 2) issuer issues 100M DIGP test to distributor
acct = server.load_account(issuer.public_key)
tx = (TransactionBuilder(acct, Network.TESTNET_NETWORK_PASSPHRASE, base_fee=100)
      .append_payment_op(destination=distributor.public_key, asset=asset, amount="100000000")
      .set_timeout(60).build())
tx.sign(issuer)
print("issue_tx", server.submit_transaction(tx)["hash"])

# 3) verify balances
for name, kp in [("issuer", issuer), ("distributor", distributor)]:
    a = server.accounts().account_id(kp.public_key).call()
    print(name, [(b.get("asset_code","XLM"), b["balance"]) for b in a["balances"]])

# save secrets locally only (never commit)
with open(".secrets.local.json","w") as f:
    json.dump({"issuer_secret": issuer.secret, "distributor_secret": distributor.secret}, f)
print("secrets_saved_local_only")
