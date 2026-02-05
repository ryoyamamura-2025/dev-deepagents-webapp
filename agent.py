"""deepagentsのエージェント設定と初期化"""

from deepagents import create_deep_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()

def create_agent():
    """
    deepagentsエージェントを作成   
    将来的に別のライブラリに変更する場合もここだけ修正すればOK
    """
    model = ChatGoogleGenerativeAI(
        model="gemini-3-flash-preview",
        temperature=1.0,  # Gemini 3.0+ defaults to 1.0
        max_tokens=None,
        timeout=None,
        max_retries=2,
        # other params...
    )

    agent = create_deep_agent(
        model=model,
        name="main-agent",
        tools=[],  # カスタムツール
        system_prompt="あなたは優秀なアシスタントです。",
        # subagents=[...],  # 必要に応じて
    )
    
    return agent

# エージェントインスタンスはシングルトンで作成
agent = create_agent()