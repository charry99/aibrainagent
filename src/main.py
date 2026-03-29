import json
import os

class BrainAgent:
    def __init__(self):
        self.memory_file = "memory.json"
        self.memory = {}
        self.load_memory()

    def load_memory(self):
        if os.path.exists(self.memory_file):
            with open(self.memory_file, "r") as f:
                self.memory = json.load(f)

    def save_memory(self):
        with open(self.memory_file, "w") as f:
            json.dump(self.memory, f, indent=4)

    def learn(self, key, value):
        self.memory[key] = value
        self.save_memory()

    def recall(self, key):
        return self.memory.get(key, "I don't remember that.")

    def respond(self, input_text):
        input_lower = input_text.lower().strip()
        if input_lower.startswith("learn "):
            parts = input_text.split(maxsplit=2)
            if len(parts) == 3:
                key, value = parts[1], parts[2]
                self.learn(key, value)
                return f"Learned: {key} is {value}"
            else:
                return "Usage: learn key value"
        elif input_lower.startswith("recall "):
            parts = input_text.split(maxsplit=1)
            if len(parts) == 2:
                key = parts[1]
                return self.recall(key)
            else:
                return "Usage: recall key"
        elif input_lower == "quit":
            return "Goodbye!"
        else:
            return "Hello, I am the AI Brain Agent. Say 'learn key value' to teach me, or 'recall key' to remember. Say 'quit' to exit."

if __name__ == "__main__":
    agent = BrainAgent()
    print("AI Brain Agent started. Type 'quit' to exit.")
    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() == "quit":
                print("Agent: Goodbye!")
                break
            response = agent.respond(user_input)
            print(f"Agent: {response}")
        except KeyboardInterrupt:
            print("\nAgent: Goodbye!")
            break