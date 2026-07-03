class PlannerAgent:

    def run(self, user_input: str, intent: str):

        plans = {

            "work_permit": [
                "Check eligibility",
                "Collect employer documents",
                "Submit permit application"
            ],

            "registration": [
                "Find your local commune",
                "Prepare passport and rental contract",
                "Register your residence"
            ],

            "health_insurance": [
                "Compare insurance providers",
                "Choose a plan",
                "Register within 3 months"
            ],

            "tax": [
                "Collect income documents",
                "Complete tax declaration",
                "Submit before the deadline"
            ]
        }

        return plans.get(intent, [
            "Search official Swiss administrative guidance"
        ])
