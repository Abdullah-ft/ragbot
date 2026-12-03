from agent import run_agent_loop

print("RAGBot agent loop test (type 'exit' to quit)\n")

while True:
    question = input("Question: ").strip()
    if question.lower() in {"exit", "quit", "q"}:
        break
    if not question:
        continue

    out = run_agent_loop(question)

    print("\n--- Tools used ---")
    if out["tools_used"]:
        for t in out["tools_used"]:
            print(f"{t['name']}({t['args']}) -> {t['result'][:150]}")
    else:
        print("None")

    print("\n--- Final answer ---")
    print(out["answer"])
    print("\n" + "=" * 50 + "\n")