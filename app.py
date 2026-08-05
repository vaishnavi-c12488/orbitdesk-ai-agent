from src.graph import graph
import json


def main():

    print("=" * 60)
    print("        OrbitDesk AI Support Agent")
    print("=" * 60)

    while True:

        question = input(
            "\nAsk a question (type 'exit' to quit): "
        ).strip()

        if question.lower() == "exit":
            print("\nThank you for using OrbitDesk AI Support Agent.")
            break

        if not question:
            print("Please enter a valid question.")
            continue

        state = {
            "question": question,

            "classification": "",

            "retrieved_documents": [],

            "answer": "",

            "verified": False,

            "sources": [],

            "confidence": 0.0,

            "requires_human": False,

            "reason": "",

            "retry_count": 0,

            "next_step": "",

            "execution_log": []
        }

        try:

            result = graph.invoke(state)

            print("\n" + "=" * 60)
            print("Answer")
            print("=" * 60)

            print(result["answer"])

            print("\nClassification :", result["classification"])
            print("Verified      :", result["verified"])
            print("Confidence    :", result["confidence"])
            print("Human Support :", result["requires_human"])

            if result["sources"]:

                print("\nSources Used:")

                for source in result["sources"]:
                    print(f"- {source}")

            if result["reason"]:

                print("\nVerification Reason:")
                print(result["reason"])

            if result["execution_log"]:

                print("\nExecution Log:")

                for step in result["execution_log"]:
                    print(f"- {step}")

            print("\n" + "=" * 60)
            print("Structured JSON Output")
            print("=" * 60)

            output = {
                "classification": result["classification"],
                "answer": result["answer"],
                "sources": result["sources"],
                "confidence": result["confidence"],
                "verified": result["verified"],
                "requires_human": result["requires_human"],
                "reason": result["reason"]
            }

            print(
                json.dumps(
                    output,
                    indent=4
                )
            )

        except Exception as e:

            print("\nAn unexpected error occurred.")
            print(e)


if __name__ == "__main__":
    main()