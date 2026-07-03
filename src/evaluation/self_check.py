class SelfCheck:

    def evaluate(self, response: str):

        checks = {
            "has_authority": "Authority" in response,
            "has_website": "http" in response,
            "has_warning": "Always verify" in response
        }

        return checks