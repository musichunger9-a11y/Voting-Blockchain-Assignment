import unittest
from voting_system import VotingSystem

class VotingTests(unittest.TestCase):
    def setUp(self):
        self.s = VotingSystem()
        self.s.add_candidate("C1", "Candidate")
        self.s.add_voter("V1", "Voter")

    def test_duplicates(self):
        self.assertIn("already exists", self.s.add_candidate("C1", "Other"))
        self.assertIn("already exists", self.s.add_voter("V1", "Other"))

    def test_vote_and_repeat(self):
        self.assertIn("successfully", self.s.cast_vote("V1", "C1"))
        self.assertIn("already voted", self.s.cast_vote("V1", "C1"))
        self.assertEqual(len(self.s.chain), 2)
        self.assertTrue(self.s.validate_chain())

    def test_invalid_ids(self):
        self.assertIn("not found", self.s.cast_vote("missing", "C1"))
        self.assertIn("not found", self.s.cast_vote("V1", "missing"))

    def test_tampering(self):
        self.s.cast_vote("V1", "C1")
        self.s.chain[1].transaction["candidate_id"] = "C2"
        self.assertFalse(self.s.validate_chain())

if __name__ == "__main__":
    unittest.main()
