import json
from rapidfuzz import fuzz

class Memory:

    FAQ_FILE = "data/chats.json"
    HISTORY_FILE = "data/history.json"

    def load_faq(self):
        with open(self.FAQ_FILE, "r") as f:
            return json.load(f)

    def find_answer(self, question):

        data = self.load_faq()

        best_score = 0
        best_answer = None

        for item in data:

            score = fuzz.ratio(
                question.lower(),
                item["question"].lower()
            )

            if score > best_score:
                best_score = score
                best_answer = item["answer"]

        print(f"Match Score: {best_score}")

        if best_score > 60:
            return best_answer

        return None

    def save_history(self, question, answer):

        try:
            with open(self.HISTORY_FILE, "r") as f:
                history = json.load(f)
        except:
            history = []

        history.append({
            "question": question,
            "answer": answer
        })

        with open(self.HISTORY_FILE, "w") as f:
            json.dump(history, f, indent=4)

    def load_history(self):

        try:
            with open(self.HISTORY_FILE, "r") as f:
                return json.load(f)
        except:
            return []