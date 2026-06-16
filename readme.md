# Mini Blockchain — Python

A minimal blockchain implementation built from scratch in pure Python with no external dependencies. Built as part of a Blockchain Learning Roadmap — Phase 1.

---

## Features

- Block structure with all core fields: `index`, `timestamp`, `data`, `previous_hash`, `nonce`, `hash`
- `calculate_hash()` using SHA-256 to fingerprint each block
- Proof of Work — mines blocks by finding a nonce that produces a hash starting with N zeros
- Chain integrity check via `is_valid()`
- Tamper attack demo — modify any block and watch the chain report invalid immediately
- Difficulty comparison — benchmarks mining time across difficulty levels 1–4

---

## Requirements

Python 3.7+ · No external libraries needed.

```bash
python blockchain.py
```

---

## How It Works

### Block

Each block is an object containing:

| Field | Type | Description |
|---|---|---|
| `index` | int | Block's position in the chain |
| `timestamp` | str | Creation time in ISO format |
| `data` | str | Transaction content |
| `previous_hash` | str | Hash of the preceding block — creates the chain link |
| `nonce` | int | Counter incremented during mining |
| `hash` | str | SHA-256 of the entire block content |

```python
block = Block(index=1, data="Alice → Bob: 5 ETH", previous_hash="000abc...")
```

**`calculate_hash()`** serializes the block's content to JSON with `sort_keys=True` for consistency, then hashes it with SHA-256. The same data always produces the same hash.

**`mine(difficulty)`** increments `nonce` repeatedly, recalculating the hash each time, until the hash starts with exactly `difficulty` leading zeros. This is Proof of Work.

### Blockchain

Manages the full chain as a list of blocks.

**`add_block(data)`** creates a new block whose `previous_hash` is taken from the latest block, mines it with PoW, then appends it to the chain.

**`is_valid()`** walks the entire chain and checks two conditions for every block:
1. The stored hash must equal the hash recomputed from current content (detects data tampering)
2. `previous_hash` must equal the hash of the preceding block (detects broken links)

---

## Why Blockchain Is Tamper-Evident

Changing the data in any block alters its hash entirely — SHA-256's avalanche effect. This breaks the link to the next block because its `previous_hash` no longer matches. An attacker would need to re-mine the modified block **and every block after it**, faster than the entire real network — practically impossible.

```
Block #1 data modified
    → Block #1 hash changes
        → Block #2 previous_hash no longer matches
            → Block #3 previous_hash no longer matches
                → is_valid() returns False
```

---

## Sample Output

```
╔══════════════════════════════════════════════════════╗
║          MINI BLOCKCHAIN — Python Demo               ║
╚══════════════════════════════════════════════════════╝

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  DEMO 1 — Build blockchain & add transactions
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⛏  Mining Block #1  (difficulty=3)...
  ✓ Mined!  nonce=1,423  attempts=1,423  time=0.012s
  hash: 000f3a8c2e1b7d94...

⛏  Mining Block #2  (difficulty=3)...
  ✓ Mined!  nonce=892  attempts=892  time=0.008s
  hash: 0007b4d9e2f1c836...

  Chain valid: True

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  DEMO 2 — Tamper attack
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  [ATTACK] Modifying Block #1 data...
  Chain valid: False   ← detected immediately

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
  DEMO 3 — Mining difficulty benchmark
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

  difficulty=1  →  0.0001s  (nonce=7)
  difficulty=2  →  0.0008s  (nonce=143)
  difficulty=3  →  0.0120s  (nonce=1,423)
  difficulty=4  →  0.1940s  (nonce=22,847)
```

---

## Concepts Covered

| Concept | What This Project Demonstrates |
|---|---|
| Block structure | How data, hashes, and links form a chain |
| SHA-256 | One-way, deterministic, avalanche effect |
| Proof of Work | Why mining costs resources and how that secures the network |
| Tamper-evidence | Modifying one block invalidates the entire chain downstream |
| Genesis block | The first block with no predecessor (`previous_hash = "0"`) |

---

## Next Steps

- [ ] Add dedicated `sender`, `receiver`, and `amount` fields instead of a single `data` string
- [ ] Implement the longest-chain rule (51% attack scenario)
- [ ] Add simple P2P networking with Python `socket`
- [ ] Move to Solidity — write the first smart contract on Ethereum

---

## License

MIT