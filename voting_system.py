import hashlib
import json
from datetime import datetime, timezone


class Block:
    def __init__(self, index, transaction, previous_hash):
        self.index = index
        self.timestamp = datetime.now(timezone.utc).isoformat()
        self.transaction = transaction
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        data = [self.index, self.timestamp, self.transaction, self.previous_hash]
        return hashlib.sha256(json.dumps(data, sort_keys=True).encode()).hexdigest()


class VotingSystem:
    def __init__(self):
        self.voters = {}
        self.candidates = {}
        self.chain = [Block(0, {"type": "GENESIS"}, "0")]

    def add_candidate(self, candidate_id, name):
        if not candidate_id or not name:
            return "ID and name cannot be empty."
        if candidate_id in self.candidates:
            return "Candidate ID already exists."
        self.candidates[candidate_id] = {"candidate_id": candidate_id, "name": name}
        return "Candidate added successfully."

    def add_voter(self, voter_id, name):
        if not voter_id or not name:
            return "ID and name cannot be empty."
        if voter_id in self.voters:
            return "Voter ID already exists."
        self.voters[voter_id] = {"voter_id": voter_id, "name": name, "has_voted": False}
        return "Voter added successfully."

    def cast_vote(self, voter_id, candidate_id):
        if voter_id not in self.voters:
            return "Voter not found."
        if candidate_id not in self.candidates:
            return "Candidate not found."
        if self.voters[voter_id]["has_voted"]:
            return "Voter has already voted."
        transaction = {"type": "VOTE", "voter_id": voter_id, "candidate_id": candidate_id}
        block = Block(len(self.chain), transaction, self.chain[-1].hash)
        self.chain.append(block)
        self.voters[voter_id]["has_voted"] = True
        return "Vote cast successfully."

    def print_blockchain(self):
        for block in self.chain:
            print(f"\nBlock: {block.index}")
            print(f"Timestamp: {block.timestamp}")
            print(f"Transaction: {json.dumps(block.transaction)}")
            print(f"Previous hash: {block.previous_hash}")
            print(f"Hash: {block.hash}")

    def validate_chain(self):
        if not self.chain:
            return False
        for i, block in enumerate(self.chain):
            if block.index != i or block.hash != block.calculate_hash():
                return False
            if i == 0:
                if block.previous_hash != "0" or block.transaction != {"type": "GENESIS"}:
                    return False
            elif block.previous_hash != self.chain[i - 1].hash:
                return False
        return True


def main():
    system = VotingSystem()
    while True:
        print("\n1. Add Candidate\n2. Add Voter\n3. Cast Vote")
        print("4. Print Blockchain\n5. Validate Chain\n6. Exit")
        try:
            choice = input("Enter choice: ").strip()
            if choice == "1":
                print(system.add_candidate(input("Candidate ID: ").strip(), input("Name: ").strip()))
            elif choice == "2":
                print(system.add_voter(input("Voter ID: ").strip(), input("Name: ").strip()))
            elif choice == "3":
                print(system.cast_vote(input("Voter ID: ").strip(), input("Candidate ID: ").strip()))
            elif choice == "4":
                system.print_blockchain()
            elif choice == "5":
                print("Blockchain is valid." if system.validate_chain() else "Blockchain is invalid.")
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Please enter 1 to 6.")
        except (EOFError, KeyboardInterrupt):
            print("\nExiting.")
            break


if __name__ == "__main__":
    main()
