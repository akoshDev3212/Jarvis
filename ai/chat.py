from ai.gemini import ai


class Chat:

    def __init__(self):
        self.history = []

    def ask(self, message):

        self.history.append(
            {
                "role": "user",
                "text": message
            }
        )

        prompt = ""

        for item in self.history:

            if item["role"] == "user":
                prompt += f"User: {item['text']}\n"

            else:
                prompt += f"Jarvis: {item['text']}\n"

        answer = ai.ask(prompt)

        self.history.append(
            {
                "role": "assistant",
                "text": answer
            }
        )

        if len(self.history) > 20:
            self.history = self.history[-20:]

        return answer


chat = Chat()