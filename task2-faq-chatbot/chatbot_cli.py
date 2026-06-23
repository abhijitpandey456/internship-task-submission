"""
FAQ Chatbot — Command-line chat interface
--------------------------------------------
A simple interactive chat loop on top of chatbot_engine.FAQChatbot.

Run:
    python chatbot_cli.py
"""

from chatbot_engine import FAQChatbot


def main():
    bot = FAQChatbot(confidence_threshold=0.25)

    print("=" * 55)
    print(" FAQ CHATBOT")
    print(" Ask me about shipping, returns, payments, or orders.")
    print(" Type 'list' to see all topics, or 'quit' to exit.")
    print("=" * 55)

    while True:
        user_input = input("\nYou: ").strip()

        if not user_input:
            continue

        if user_input.lower() in ("quit", "exit", "bye"):
            print("Bot: Goodbye! Have a great day.")
            break

        if user_input.lower() == "list":
            print("Bot: Here are the topics I can help with:")
            for q in bot.list_faqs():
                print(f"   - {q}")
            continue

        result = bot.get_response(user_input)
        print(f"Bot: {result['answer']}")

        # Show the match info for transparency/debugging during development.
        # (In a production UI you'd likely hide this from end users.)
        if result["matched_question"]:
            print(f"     [matched: \"{result['matched_question']}\" | "
                  f"confidence: {result['confidence']}]")


if __name__ == "__main__":
    main()
