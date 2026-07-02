from src.agents.intent_agent import IntentAgent
from src.agents.planner_agent import PlannerAgent
from src.agents.research_agent import ResearchAgent
from src.agents.response_agent import ResponseAgent 
 
class Orchestrator:
    def __init__(self):
        self.intent = IntentAgent()
        self.planner = PlannerAgent()
        self.research = ResearchAgent()
        self.response = ResponseAgent()

    def handle(self, user_input: str):
        intent = self.intent.run(user_input)

        plan = self.planner.run(user_input, intent)

        research_data = self.research.run(intent, plan)   
        
        final = self.response.run(user_input, intent, plan, research_data)

        return final