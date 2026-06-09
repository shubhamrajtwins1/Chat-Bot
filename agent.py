import ollama
from config import MODEL_NAME
from memory import Memory

class ChatAgent:

    def __init__(self):

        self.memory = Memory()
        self.messages = []

    def chat(self, user_message):

        answer = self.memory.find_answer(user_message)

        if answer:
            self.memory.save_history(
                user_message,
                answer
            )
            return answer

        self.messages.append({
            "role": "user",
            "content": user_message
        })

        response = ollama.chat(
            model=MODEL_NAME,
            messages=self.messages
        )

        answer = response["message"]["content"]

        self.memory.save_history(
            user_message,
            answer
        )

        return answer
