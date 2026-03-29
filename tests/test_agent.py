import unittest
import os
import json
from src.main import BrainAgent

class TestBrainAgent(unittest.TestCase):
    def setUp(self):
        self.agent = BrainAgent()
        # Clean up any existing memory file
        if os.path.exists(self.agent.memory_file):
            os.remove(self.agent.memory_file)

    def tearDown(self):
        if os.path.exists(self.agent.memory_file):
            os.remove(self.agent.memory_file)

    def test_learn_and_recall(self):
        self.agent.learn("name", "Alice")
        self.assertEqual(self.agent.recall("name"), "Alice")
        self.assertEqual(self.agent.recall("unknown"), "I don't remember that.")

    def test_persistence(self):
        self.agent.learn("color", "blue")
        # Create new agent to test loading
        new_agent = BrainAgent()
        self.assertEqual(new_agent.recall("color"), "blue")

    def test_respond_learn(self):
        response = self.agent.respond("learn fruit apple")
        self.assertEqual(response, "Learned: fruit is apple")
        self.assertEqual(self.agent.recall("fruit"), "apple")

    def test_respond_recall(self):
        self.agent.learn("animal", "dog")
        response = self.agent.respond("recall animal")
        self.assertEqual(response, "dog")

    def test_respond_unknown(self):
        response = self.agent.respond("hello")
        self.assertIn("Hello, I am the AI Brain Agent", response)

if __name__ == "__main__":
    unittest.main()