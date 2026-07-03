from src.mcp.server import SwissMCPServer


class ResearchAgent:

    def __init__(self):
        self.mcp = SwissMCPServer()

    def _extract_intent(self, user_input: str) -> str:
        text = user_input.lower()

        if "work" in text:
            return "work_permit"

        if "register" in text:
            return "registration"

        if "insurance" in text or "health" in text:
            return "health_insurance"

        return "general"

    def run(self, user_input: str, plan=None):

        intent = self._extract_intent(user_input)

        try:
            official = self.mcp.get_official_source(intent)

            return {
                "intent": intent,
                "authority": official.get("authority", "Swiss Government"),
                "website": official.get("website", "https://www.ch.ch/en/"),
                "note": official.get(
                    "note",
                    "Information retrieved from official Swiss administration."
                ),
                "sources": [
                    official.get("website", "https://www.ch.ch/en/")
                ]
            }

        except Exception:
            return {
                "intent": intent,
                "authority": "Swiss Government",
                "website": "https://www.ch.ch/en/",
                "note": "Fallback: official Swiss portal",
                "sources": ["https://www.ch.ch/en/"]
            }