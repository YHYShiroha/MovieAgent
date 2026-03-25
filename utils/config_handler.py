"""
配置加载模块：负责从YAML文件中加载RAG、Chroma数据库、提示词和Agent的配置数据，并提供全局访问接口。
"""
import yaml
from utils.tools import get_abs_path

def load_rag_config(config_path: str = get_abs_path("config/rag.yml"), encoding: str = "utf-8") -> dict:
    """
    加载RAG配置文件
    Args:
        config_path (str): 配置文件的相对路径，默认为 "config/rag.yml"
        encoding (str): 配置文件的编码格式，默认为 "utf-8"
    Returns:
        dict: 加载后的RAG配置数据
    """
    with open(config_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)

def load_chroma_config(config_path: str = get_abs_path("config/chroma.yml"), encoding: str = "utf-8") -> dict:
    """
    加载Chroma数据库配置文件
    Args:
        config_path (str): 配置文件的相对路径，默认为 "config/chroma.yml"
        encoding (str): 配置文件的编码格式，默认为 "utf-8"
    Returns:
        dict: 加载后的Chroma数据库配置数据
    """
    with open(config_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)


def load_prompts_config(config_path: str = get_abs_path("config/prompts.yml"), encoding: str = "utf-8") -> dict:
    """
    加载提示词配置文件
    Args:
        config_path (str): 配置文件的相对路径，默认为 "config/prompts.yml"
        encoding (str): 配置文件的编码格式，默认为 "utf-8"
    Returns:
        dict: 加载后的提示词配置数据
    """
    with open(config_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)

def load_agent_config(config_path: str = get_abs_path("config/agent.yml"), encoding: str = "utf-8") -> dict:
    """
    加载Agent配置文件
    Args:
        config_path (str): 配置文件的相对路径，默认为 "config/agent.yml"
        encoding (str): 配置文件的编码格式，默认为 "utf-8"
    Returns:
        dict: 加载后的Agent配置数据
    """
    with open(config_path, "r", encoding=encoding) as f:
        return yaml.load(f, Loader=yaml.FullLoader)

# 方便在其他模块中直接导入配置数据
rag_config = load_rag_config()
chroma_config = load_chroma_config()
prompts_config = load_prompts_config()
agent_config = load_agent_config()

if __name__ == "__main__":
    print("RAG Config:", rag_config)
    print("Chroma Config:", chroma_config)
    print("Prompts Config:", prompts_config)
    print("Agent Config:", agent_config)