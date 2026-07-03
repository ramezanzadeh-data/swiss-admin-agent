class Guardrails:

    blocked_words = [
        "hack",
        "illegal",
        "fraud"
    ]

    def check(self, user_input: str):

        text = user_input.lower()

        for word in self.blocked_words:
            if word in text:
                return False

        return True