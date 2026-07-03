from src.core.orchestrator import Orchestrator


def run():
    agent = Orchestrator()

    print("🇨🇭 Swiss Admin Navigator Agent")
    while True:
        user_input = input("\nUser: ")
        if user_input.lower() in ["exit", "quit"]:
            break

        result = agent.handle(user_input)
        print("\nAgent:\n", result)


if __name__ == "__main__":
    run()
