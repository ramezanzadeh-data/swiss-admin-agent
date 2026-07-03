class ResponseAgent:

    def run(self, user_input, intent, plan, research_data):

        return f"""
🇨🇭 Swiss Admin Navigator

📌 Intent:
{intent}

📋 Steps:
{chr(10).join('- ' + p for p in plan)}

🏛 Authority:
{research_data['authority']}

🌐 Official Website:
{research_data['website']}

📝 Information:
{research_data['note']}

⚠️ Always verify with your canton before submitting any application.
"""
