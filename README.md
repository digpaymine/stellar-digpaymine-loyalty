# DIGPAYMINE Loyalty Points on Stellar (Testnet Demo)

DIGPAYMINE is a loyalty-points community from Indonesia. Members collect
loyalty points through daily participation and digital-safety education
(AmanDigital). This project explores Stellar as a fast, low-cost rail for
loyalty rewards: an issuer account creates the DIGP test asset, a distributor
holds the supply, and members receive rewards to their own Stellar account.

> **Testnet only.** DIGP here is a Stellar testnet demo asset with no real
> value. It is not sold, not an investment, and not the production token.

## Live on Stellar Testnet

- Asset: `DIGP`
- Issuer: `GAWB6WCY4P7HL5LRQSDLYB6FSXSGV4E5KUXO56ICSWYDEUYD6QNWC4IR`
- Distributor: `GCU6KDC4OSZTY35VCPEURATZ6UDRZK73QVZYX3VP4TNBAENQ4QQELDST`
- Demo user: `GD3ICAL6LOWEYCAEF2Q3MPIUC6ZXQ3OLUMBXPSWFBEKIEMYSNHHPQBNQ`
- Supply issued: 100,000,000 DIGP (test)

### Proof transactions (Horizon testnet)

| Step | Tx hash |
|---|---|
| Fund issuer (Friendbot) | `8bdc3e0eee976f1f92935791c9f702a7da0eed419254dfa4bc281b49ea42a1a9` |
| Fund distributor (Friendbot) | `7ae6c4099d7f8ccd56dc782c98435e12a7d5a9659c23124cc39ceaecd2382d65` |
| Distributor trustline | `89c1645256abff27cf2818dd26484872817130e70236ba0decacb35242af1415` |
| Issue 100M DIGP test | `49906369583e42a03745fc3b920ea5c5edea9e51a8b4bce635129b14282912c5` |
| User trustline | `c46473be8daeb41541409adc16ef47ecceb58a1804da8fb88e429bab196a5e6d` |
| Loyalty reward 1,000 DIGP test | `a2d3be6ff5252da7be24a21bcf05e38b1c4a0a5158f996350995f591aef7afd7` |

Explorer: https://stellar.expert/explorer/testnet/tx/49906369583e42a03745fc3b920ea5c5edea9e51a8b4bce635129b14282912c5

## Run it

```bash
python3 -m venv .venv && .venv/bin/pip install stellar-sdk
.venv/bin/python issue_digp_test.py   # create issuer/distributor, issue supply
.venv/bin/python reward_demo.py       # send a 1,000 DIGP test loyalty reward
```

Secrets are written to `.secrets.local.json` (git-ignored, never commit).

## Roadmap

1. Loyalty points stay off-chain while permits are completed (compliance first).
2. Stellar testnet rewards pilot with community ambassadors.
3. Mainnet only after legal review, audit, and licensed partners are in place.

## Team

DIGPAYMINE (PT DIGPAY TEKNOLOGI INDONESIA), Jakarta, Indonesia.
Founder: Rizky Erlangga.
