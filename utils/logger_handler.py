"""
日志处理模块：提供一个统一的日志记录器配置，支持同时输出到控制台和文件
"""
from utils.tools import get_abs_path
from datetime import datetime
import os
import logging

# 日志存储路径
LOG_ROOT = get_abs_path("logs/")

# 确保日志目录存在
os.makedirs(LOG_ROOT, exist_ok=True)

# 日志格式配置
# 时间、模块名称、日志级别、文件名和行号，以及日志消息内容
DEFAULT_LOG_FORMAT = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(message)s'
)

def get_logger(
    name: str = "MovieAgent",    
    console_level: int = logging.INFO,
    file_level: int = logging.DEBUG,
    log_file = None
) -> logging.Logger:
    """
    获取配置好的日志记录器
    Args:
        name (str): 日志记录器的名称，默认为 "MovieAgent"
        console_level (int): 控制台日志级别，默认为 logging.INFO
        file_level (int): 文件日志级别，默认为 logging.DEBUG
        log_file (str): 日志文件路径，如果为 None 则使用默认路径和命名规则
    Returns:
        logging.Logger: 配置好的日志记录器实例
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG) # 设置日志记录器的默认级别为 DEBUG

    # 避免重复添加处理器
    if logger.handlers:
        return logger

    # 控制台处理器
    console_handler = logging.StreamHandler()
    console_handler.setLevel(console_level)
    console_handler.setFormatter(DEFAULT_LOG_FORMAT)

    logger.addHandler(console_handler)

    # 文件处理器
    if not log_file:
        # 默认日志文件名为 "logs/MovieAgent_YYYY-MM-DD.log"
        log_file = os.path.join(LOG_ROOT, f"{name}_{datetime.now().strftime('%Y-%m-%d')}.log")
    
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(file_level)
    file_handler.setFormatter(DEFAULT_LOG_FORMAT)

    logger.addHandler(file_handler)

    return logger

# 快捷获取日志记录器
logger = get_logger()

if __name__ == "__main__":
    # 测试日志记录器
    """
    logging 模块的日志级别定义如下：
    CRITICAL = 50
    FATAL = CRITICAL
    ERROR = 40
    WARNING = 30
    WARN = WARNING
    INFO = 20
    DEBUG = 10
    NOTSET = 0
    """
    logger.debug("这是一个调试日志") # 不会显示在控制台，因为默认控制台级别是 INFO
    logger.info("这是一个信息日志")
    logger.warning("这是一个警告日志")
    logger.error("这是一个错误日志")
    logger.critical("这是一个严重错误日志")