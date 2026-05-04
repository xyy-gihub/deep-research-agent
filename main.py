import os
from agents import FetcherAgent, AnalystAgent, DebaterAgent

def main():
    print("==================================================")
    print("      深度投研多 Agent 协作系统 - 全自动执行")
    print("==================================================")
    
    # 检查 API Key
    api_key = os.getenv("OPENAI_API_KEY", "dummy")
    if api_key == "dummy" or api_key == "your_api_key_here":
        print("【警告】未检测到有效的 API Key。目前为模拟运行模式。")
        print("如果您想看到真实的 AI 分析结果，请在 .env 中填入 Key。")
        print("==================================================")
        
    target_company = "NVIDIA"
    
    # 初始化 Agents
    fetcher = FetcherAgent()
    analyst = AnalystAgent()
    debater = DebaterAgent()
    
    # 第一步：信息抓取
    fetched_data = fetcher.fetch_and_summarize(target_company)
    print(f"\n--- [情报收集完成] ---\n{fetched_data}")
    
    # 第二步：精读分析
    analysis_data = analyst.analyze(target_company, fetched_data)
    print(f"\n--- [深度分析完成] ---\n{analysis_data}")
    
    # 第三步：红蓝对抗与报告生成
    final_report = debater.debate_and_report(target_company, analysis_data)
    print("\n================ 最终投研报告 ================\n")
    print(final_report)
    
    # 将报告写入文件
    filename = f"{target_company}_研究报告.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(final_report)
    print(f"\n报告已保存为 {filename}")

if __name__ == "__main__":
    main()
