from src.mcp.server import SwissMCPServer


class ResearchAgent:

    def __init__(self):
        self.mcp = SwissMCPServer()

    def run(self, user_input: str, plan):

        text = user_input.lower()

        if "work" in text:
            intent = "work_permit"

        elif "register" in text:
            intent = "registration"

        elif "insurance" in text:
            intent = "health_insurance"

        else:
            intent = "general"

        official = self.mcp.get_official_source(intent)

        return {
            "authority": official["authority"],
            "website": official["website"],
            "note": "Information retrieved from official Swiss administration."
        }