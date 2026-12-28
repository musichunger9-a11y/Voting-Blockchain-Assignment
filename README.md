# Voting Management System on a Simple Blockchain

## Run
Requires Python 3. No external packages needed.

```bash
python voting_system.py
```

## Menu
1. Add Candidate
2. Add Voter
3. Cast Vote
4. Print Blockchain
5. Validate Chain
6. Exit

Each successful vote creates a block containing a transaction, timestamp, previous hash and SHA-256 hash. Duplicate voter/candidate IDs and repeat voting are rejected. Chain validation checks indexes, hashes, the genesis block and links.

## Test
```bash
python -m unittest discover -s tests
```

## Limitations
This is an educational, in-memory application. Restarting clears data. It does not provide persistent storage, authentication, secret ballots, distributed consensus or production-grade election security.
