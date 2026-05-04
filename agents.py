import os
from openai import OpenAI
from tools import search_news
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY", "dummy"),
    base_url=os.getenv("OPENAI_API_BASE", "https://api.openai.com/v1")
)
MODEL_NAME = os.getenv("MODEL_NAME", "gpt-4o")

class SimpleAgent:
    def __init__(self, role: str, backstory: str):
        self.role = role
        self.system_prompt = f"你是一个{role}。\n背景设定：{backstory}\n请严格按照你的角色设定回答问题。"
        
    def run(self, user_prompt: str) -> str:
        if client.api_key == "dummy" or client.api_key == "your_api_key_here":
            return "[系统提示：未配置真实有效的 API Key，此为模拟输出，请在 .env 中配置 Key 才能获得真实分析]"
            
        try:
            response = client.chat.completions.create(
                model=MODEL_NAME,
                messages=[
                    {"role": "system", "content": self.system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Agent 运行错误: {str(e)}"

# 1. 信息抓取 Agent
class FetcherAgent(SimpleAgent):
    def __init__(self):
        super().__init__(
            role="资深情报员",
            backstory="你擅长从海量的互联网搜索结果中提取出与目标公司最相关的核心资讯。你总是能客观、精准地总结搜索结果。"
        )
    
    def fetch_and_summarize(self, company_name: str) -> str:
        print(f"[{self.role}] 正在搜索 {company_name} 的最新资讯...")
        search_query = f"{company_name} 最新财报 核心业务进展 市场新闻"
        raw_data = search_news(search_query, max_results=8)
        
        prompt = f"以下是我为你搜索到的关于【{company_name}】的最新资讯：\n\n{raw_data}\n\n请将这些信息进行去重和总结，提取出最重要的事实（限制在500字以内）。"
        return self.run(prompt)

# 2. 长文本精读与逻辑抽取 Agent
class AnalystAgent(SimpleAgent):
    def __init__(self):
        super().__init__(
            role="资深财务与战略分析师",
            backstory="你具有极强的逻辑分析能力，能够从繁杂的资讯中一眼看穿公司的核心增长驱动力和潜在隐患。"
        )
        
    def analyze(self, company_name: str, fetched_info: str) -> str:
        print(f"[{self.role}] 正在对 {company_name} 的情报进行深度逻辑抽取...")
        prompt = f"目标公司：{company_name}\n输入情报：\n{fetched_info}\n\n请深度分析上述情报，并分别列出【利好因素（看多逻辑）】和【利空因素（看空逻辑/风险）】。请使用清晰的条列表达。"
        return self.run(prompt)

# 3. 红蓝对抗 Agent
class DebaterAgent(SimpleAgent):
    def __init__(self):
        super().__init__(
            role="投资决策委员会红蓝对抗组长",
            backstory="你负责主持投资决策的最终辩论。你会综合看多逻辑和看空逻辑，进行极限施压，并输出最终的深度投研报告。"
        )
        
    def debate_and_report(self, company_name: str, analysis_result: str) -> str:
        print(f"[{self.role}] 正在进行红蓝对抗并生成最终投研报告...")
        prompt = f"目标公司：{company_name}\n分析师提供的事实与逻辑：\n{analysis_result}\n\n请你扮演蓝军（全力看多）和红军（全力看空）进行内部辩论。辩论结束后，请输出一份最终的深度投研报告（Markdown 格式），内容包含：\n1. 项目概述\n2. 核心逻辑（蓝军观点）\n3. 风险提示与压力测试（红军观点）\n4. 最终投资建议（综合判断）"
        return self.run(prompt)
