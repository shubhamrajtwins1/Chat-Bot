from agent import ChatAgent

def main():

    agent = ChatAgent()

    print("AI Chatbot Started")
    print("Type 'exit' to quit")

    while True:

        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            break

        response = agent.chat(user_input)

        print(f"\nBot: {response}")

if __name__ == "__main__":
    main()