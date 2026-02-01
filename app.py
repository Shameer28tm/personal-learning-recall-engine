from memory import add_learning
from recall import recall_learning

def main():
    while True:
        print("\n1. Add Learning")
        print("2. Recall Learning")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            text = input("What did you learn?\n> ")
            topic = input("Topic (optional): ") or "general"
            add_learning(text, topic)
            print("Saved ✓")

        elif choice == "2":
            query = input("Ask your memory:\n> ")
            results = recall_learning(query)
            print("\nRelevant Learnings:")
            for r in results:
                print("-", r)

        elif choice == "3":
            break

if __name__ == "__main__":
    main()