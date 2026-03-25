"""
中间件模块：包含工具执行的监控、模型执行前的日志输出、动态切换提示词等功能。
"""
from typing import Callable
from langchain.agents.middleware import wrap_tool_call, before_model, dynamic_prompt, ModelRequest
from langchain.agents import AgentState
from langchain.tools.tool_node import ToolCallRequest
from langchain_core.messages import ToolMessage
from langgraph.types import Command
from langgraph.runtime import Runtime
from utils.logger_handler import logger
from utils.prompt_loader import load_main_prompts, load_report_prompt

@wrap_tool_call
def monitor_tool(
    request: ToolCallRequest,
    handler: Callable[[ToolCallRequest], ToolMessage | Command],
) -> ToolMessage | Command:
    """
    工具执行的监控
    Args:
        request (ToolCallRequest): 工具调用请求对象，包含工具调用的相关信息
        handler (Callable[[ToolCallRequest], ToolMessage | Command]): 工具调用处理函数，接受工具调用请求对象并返回工具调用结果
    Returns:
        ToolMessage | Command: 工具调用结果，可以是ToolMessage对象或Command对象
    """
    logger.info(f"[monitor_tool] 执行工具: {request.tool_call['name']}")
    logger.info(f"[monitor_tool] 传入参数: {request.tool_call['args']}")

    try:
        result =  handler(request)
        logger.info(f"[monitor_tool] 工具调用成功: {request.tool_call['name']}")

        # 标记是否为报告生成工具调用，方便后续切换提示词
        if request.tool_call['name'] == "fill_context_for_report":
                request.runtime.context["report"] = True

        return result
    except Exception as e:
        logger.error(f"[monitor_tool] 工具调用失败: {request.tool_call['name']}, 错误信息: {e}")
        raise e

@before_model
def log_before_model(
    state: AgentState,
    runtime: Runtime,
):
    """
    在模型执行前输出日志
    Args:
        state (AgentState): 智能体的状态对象，包含智能体当前的消息列表等信息
        runtime (Runtime): 智能体的运行时对象，包含智能体的运行中的上下文信息
    """
    logger.info(f"[log_before_model] 即将调用模型，带有{len(state['messages'])}条消息")
    logger.debug(f"[log_before_model] {type(state['messages'][-1]).__name__} | 消息内容: {state['messages'][-1].content.strip()}")
    
    return None

@dynamic_prompt     # 每一次在生成提示词之前调用此函数
def report_prompt_switch(request: ModelRequest):
    """
    动态切换提示词
    """
    is_report = request.runtime.context.get("report", False)
    if is_report:
        return load_report_prompt()
    else:
        return load_main_prompts()