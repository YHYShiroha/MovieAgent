"""
ReActAgent是一个基于ReAct（Reasoning and Acting）框架的智能代理系统，旨在通过结合推理
和行动来处理用户查询并生成响应。该代理系统利用了多个工具和中间件来增强其功能，包括文本摘
要、获取城市ID、查询天气信息、获取用户数据以及为报告填充上下文等功能。同时，监控工具和日
志记录中间件帮助跟踪代理的行为和性能，以便进行优化和调试。通过流式响应机制，ReAct Agent
能够逐步生成响应内容，为用户提供更流畅的交互体验。
"""
from langchain.agents import create_agent
from model.factory import chat_model
from utils.prompt_loader import load_main_prompts
from agent.tools.agent_tools import rag_summarize, get_city_id, get_weather, get_user_data, fill_context_for_report
from agent.tools.middleware import monitor_tool, log_before_model, report_prompt_switch

class ReactAgent:
    def __init__(self):
        # 创建一个ReactAgent实例，初始化聊天模型和工具，并将它们组合成一个完整的代理系统。
        self.agent = create_agent(
            model=chat_model,
            system_prompt=load_main_prompts(),
            tools=[rag_summarize, get_city_id, get_weather, get_user_data, fill_context_for_report],
            middleware=[monitor_tool, log_before_model, report_prompt_switch],
        )

    def execute_stream(self, query: str):
        """
        Agent执行函数：接受用户的查询输入，并通过代理系统进行处理，生成一个流式的响应输出。
        Args:
            query (str): 用户的查询文本
        Yields:
            str: 生成的响应文本，逐步输出以实现流式响应效果
        """
        input_dict = {
            "messages": [
                {"role": "user", "content": query},
            ],
        }

        # contxt就是上下文 runtime 中的信息，就是我们做提示词切换的标记
        for chunk in self.agent.stream(input_dict, stream_mode="values", context={"report": False}):
            latest_message = chunk["messages"][-1]
            if latest_message.content:
                yield latest_message.content.strip() + "\n"

if __name__ == "__main__":
    agent = ReactAgent()
    query = "推荐几部用户2喜欢看的电影，生成一份报告"
    for response in agent.execute_stream(query):
        print(response, end="", flush=True)