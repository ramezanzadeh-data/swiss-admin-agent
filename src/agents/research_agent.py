class ResearchAgent:

    def run(self, user_input: str, plan):

        knowledge = {
            "work_permit": {
                "authority": "State Secretariat for Migration (SEM)",
                "website": "https://www.sem.admin.ch/",
                "note": "Work permits depend on nationality, employer sponsorship and canton."
            },

            "registration": {
                "authority": "Local Commune",
                "website": "https://www.ch.ch/en/",
                "note": "Registration is usually required within 14 days after arrival."
            },

            "health_insurance": {
                "authority": "Federal Office of Public Health",
                "website": "https://www.bag.admin.ch/",
                "note": "Health insurance is mandatory in Switzerland."
            }
        }

        text = user_input.lower()

        if "work" in text:
            return knowledge["work_permit"]

        if "register" in text:
            return knowledge["registration"]

        if "insurance" in text:
            return knowledge["health_insurance"]

        return {
            "authority": "Swiss Government",
            "website": "https://www.ch.ch/en/",
            "note": "Please consult the official Swiss administration portal."
        }