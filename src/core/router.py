class Router:
    def route(self, intent):
        return {
            "use_web": True if intent != "general_admin" else False,
            "use_rag": True
        }
