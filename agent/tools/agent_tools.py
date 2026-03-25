"""
智能体工具模块：提供各种工具类和函数，供智能体在执行任务时使用，帮助智能体更高效地完成任务。
"""
from langchain_core.tools import tool
from rag.rag_service import RagSummarizeService
from utils.tools import get_abs_path, HEFENG_API_HOST, HEFENG_JWT_TOKEN
from utils.logger_handler import logger
from utils.config_handler import agent_config
import requests
import os

@tool(description="从向量知识库中检索参考资料并总结")
def rag_summarize(query: str) -> str:
    """
    调用RAG总结服务：根据用户的提问调用RAG总结服务，获取相关文档内容并生成一个总结性的回答。
    Args:
        query (str): 用户的提问文本
    Returns:
        str: 生成的总结性回答文本
    """
    rag = RagSummarizeService()
    return rag.rag_summarize(query)

@tool(description="输入城市名称，行政区划参数（可选，默认不传入，只在出现城市名相同，会产生歧义的情况下传入），返回城市id")
def get_city_id(city_name: str, adm: str = None) -> str:
    """
    获取城市id：调用第三方天气API（和风天气），根据输入的城市名称获取对应的城市id。
    Args:
        city_name (str): 用户提供的城市名称
        adm (str, optional): 可选的行政区划参数，帮助更准确地定位城市。默认为None。
    Returns:
        str: 获取到的城市id文本
    """
    url = f"https://{HEFENG_API_HOST}/geo/v2/city/lookup"
    params = {
        "location": city_name,
        "adm": adm,
    }
    headers = {
        "Authorization": f"Bearer {HEFENG_JWT_TOKEN}",
    }

    try:
        response = requests.get(url, params=params, headers=headers)
        response.raise_for_status()
        city_data = response.json()
        city_id = city_data['location'][0]['id']
        return city_id
    except requests.RequestException as e:
        logger.error(f"[get_city_id] 获取城市ID失败: {e}")
        raise e
    

@tool(description="输入城市id，返回字典格式的城市天气信息")
def get_weather(city_id: str) -> dict:
    """
    获取天气信息：调用第三方天气API（和风天气），根据输入的城市id获取当前的天气信息。
    Args:
        city_id (str): 用户提供的城市id
    Returns:
        dict: 获取到的天气信息字典，包括当前温度、天气状况等详细信息
    """
    
    url = f"https://{HEFENG_API_HOST}/v7/weather/now"
    params = {
        "location": city_id,
    }
    headers = {
        "Authorization": f"Bearer {HEFENG_JWT_TOKEN}",
    }

    try:
        response = requests.get(url, params=params, headers=headers)
        response.raise_for_status()
        weather_data = response.json()
        return weather_data
    except requests.RequestException as e:
        logger.error(f"[get_weather] 获取城市天气信息失败: {e}")
        raise e

@tool(description="查询用户喜好电影工具，输入用户ID，返回字典格式的用户数据")
def get_user_data(user_id: int) -> dict:
    """
    根据用户ID查询用户数据：从本地CSV文件中读取用户数据，根据输入的用户ID获取对应的用户信息，并返回一个字典格式的数据。
    CSV文件为一份用户电影喜好数据，第一行是字段名，后续每行是一个用户的数据。用户ID对应CSV文件中的行号（从1开始），例如：用户ID为1对应CSV文件中的第二行数据。
    Args:
        user_id (int): 用户ID，必须为正整数
    Returns:
        dict: 获取到的用户数据字典，包括用户的基本信息和喜好电影等详细信息
    """
    file_path = get_abs_path(agent_config["user_data_file"])
    
    if not os.path.exists(file_path):
        logger.error(f"[get_user_data] 用户数据文件不存在: {file_path}")
        raise FileNotFoundError("用户数据文件不存在")

    data = {}
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            lines = file.readlines()
            if not lines:
                logger.error(f"[get_user_data] 用户数据文件为空: {file_path}")
                raise ValueError("用户数据文件为空")
            
            keys = lines[0].strip().split(",")
            if user_id < 1 or user_id >= len(lines):
                logger.error(f"[get_user_data] 用户ID超出范围: {user_id}")
                raise ValueError("用户ID超出范围")
            
            values = lines[user_id].strip().split(",")
            data = dict(zip(keys, values))
        return data
    except Exception as e:
        logger.error(f"[get_user_data] 获取用户数据失败: {e}")
        raise e

@tool(description="无入参，无返回值，调用后触发中间件自动为报告生成的场景动态注入上下文信息，为后续提示词切换提供上下文信息")
def fill_context_for_report():
    return "fill_context_for_report 已调用"

# 后续可以添加更多的工具函数，例如：获取用户地理位置（高德）、调用其他API获取数据等。

if __name__ == "__main__":
    # 测试天气查询工具（注释掉 tool 装饰器后才能直接调用函数进行测试）
    # location = "北京"
    # print(get_weather(get_city_id(location)))

    # 测试用户数据查询工具（注释掉 tool 装饰器后才能直接调用函数进行测试）
    # user_id = 15
    # print(get_user_data(user_id))

    query = "查询圣经密码战这部电影在知识库中的所有信息"
    print(rag_summarize(query))
