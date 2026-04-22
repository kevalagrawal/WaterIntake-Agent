import os
from langchain_openai import ChatOpenAI
from langchain.schema import HumanMessage
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(
    api_key=OPENAI_API_KEY,
    base_url="https://openrouter.ai/api/v1/",
    model="anthropic/claude-4.6-opus-fast-20260407",
    temperature=0.5)

class WaterIntakeAgent:
    def __init__(self):
        self.history=[]

    def analyze_intake(self,intake_ml):
        prompt=f"""
        You are a hydration assistant. The user has consumed {intake_ml}ml of water today. Provide a hydration suggest if he/she may need to drink more water
        """

        response = llm.invoke([HumanMessage(content=prompt)])
        return response.content

if __name__ == "__main__":
    agent = WaterIntakeAgent()
    intake = 1500
    feedback=agent.analyze_intake(intake)
    print(f"Hydration Analysis : {feedback}")