from duckduckgo_search import DDGS

def search_news(query: str, max_results: int = 5) -> str:
    """使用 DuckDuckGo 搜索指定查询的新闻和资讯"""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
            
        formatted_results = []
        for r in results:
            formatted_results.append(f"标题: {r.get('title')}\n摘要: {r.get('body')}\n链接: {r.get('href')}\n")
            
        return "\n".join(formatted_results)
    except Exception as e:
        return f"搜索失败: {e}"
