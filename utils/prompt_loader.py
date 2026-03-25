"""

"""
from utils.config_handler import prompts_config
from utils.tools import get_abs_path
from utils.logger_handler import logger

def load_main_prompts() -> dict:
    """
    从配置文件中加载主提示词
    Returns:
        dict: 主提示词内容
    """
    try:
        main_prompt_path = get_abs_path(prompts_config["main_prompt_path"])
    except KeyError as e:
        logger.error(f"[load_main_prompts] 配置文件中缺少 'main_prompt_path' 键")
        raise e
    
    try:
        return open(main_prompt_path, 'r', encoding='utf-8').read()
    except Exception as e:
        logger.error(f"[load_main_prompts] 加载主提示词失败")
        raise e

def load_rag_summarize_prompt() -> str:
    """
    从配置文件中加载RAG总结提示词
    Returns:
        str: RAG总结提示词内容
    """
    try:
        rag_summarize_prompt_path = get_abs_path(prompts_config["rag_summarize_prompt_path"])
    except KeyError as e:
        logger.error(f"[load_rag_summarize_prompt] 配置文件中缺少 'rag_summarize_prompt_path' 键")
        raise e
    
    try:
        return open(rag_summarize_prompt_path, 'r', encoding='utf-8').read()
    except Exception as e:
        logger.error(f"[load_rag_summarize_prompt] 加载RAG总结提示词失败")
        raise e

def load_report_prompt() -> str:
    """
    从配置文件中加载报告提示词
    Returns:
        str: 报告提示词内容
    """
    try:
        report_prompt_path = get_abs_path(prompts_config["report_prompt_path"])
    except KeyError as e:
        logger.error(f"[load_report_prompt] 配置文件中缺少 'report_prompt_path' 键")
        raise e
    
    try:
        return open(report_prompt_path, 'r', encoding='utf-8').read()
    except Exception as e:
        logger.error(f"[load_report_prompt] 加载报告提示词失败")
        raise e

if __name__ == "__main__":
    main_prompts = load_main_prompts()
    print(main_prompts)
    rag_summarize_prompt = load_rag_summarize_prompt()
    print(rag_summarize_prompt)
    report_prompt = load_report_prompt()
    print(report_prompt)