# test_cli.py
from memory import add_learning
from recall import recall_learning

print("=== ADDING LEARNING ===")
add_learning(
    text="Learned REST vs GraphQL trade-offs",
    topic="api"
)
print("Saved.\n")

print("=== RECALLING ===")
results = recall_learning("APIs")

for r in results:
    print("-", r)