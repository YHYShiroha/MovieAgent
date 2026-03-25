"""
文件处理模块：包含文件MD5计算、目录文件过滤和CSV文件加载等功能
"""
from langchain_community.document_loaders import CSVLoader 
from langchain_core.documents import Document
from utils.logger_handler import logger
import os, hashlib

def get_file_md5_hex(file_path: str):
    """
    获取文件的MD5值（十六进制字符串）
    Args:
        file_path (str): 文件路径
    Returns:
        str: 文件的MD5值（十六进制字符串），如果文件不存在或发生错误则返回None
    """
    if not os.path.exists(file_path):
        logger.error(f"[get_file_md5_hex] 文件不存在: {file_path}")
        return None
    
    if not os.path.isfile(file_path):
        logger.error(f"[get_file_md5_hex] 不是一个文件: {file_path}")
        return None
    
    md5_obj = hashlib.md5()

    chunk_size = 4096   # 4KB
    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(chunk_size):
                md5_obj.update(chunk)
        return md5_obj.hexdigest()
    except Exception as e:
        logger.error(f"[get_file_md5_hex] 计算MD5失败: {e}")
        return None

def listdir_with_allowed_type(folder_path: str, allowed_types: tuple = ('.csv')):
    """
    列出指定目录下的所有文件，过滤掉不允许的文件类型
    Args:
        folder_path (str): 目录路径
        allowed_types (tuple): 允许的文件类型（例如：('.csv')）
    Returns:
        tuple: 包含所有符合条件的文件路径的元组，如果目录不存在或发生错误则返回空元组
    """
    files = []
    
    if not os.path.exists(folder_path):
        logger.error(f"[listdir_with_allowed_type] 目录不存在: {folder_path}")
        return files
    
    if not os.path.isdir(folder_path):
        logger.error(f"[listdir_with_allowed_type] 不是一个目录: {folder_path}")
        return files
    
    for item in os.listdir(folder_path):
        if item.endswith(allowed_types):
            files.append(os.path.join(folder_path, item))
    
    return tuple(files)

def csv_loader(file_path: str) -> list[Document]:
    """
    加载CSV文件并返回其内容
    """
    loader = CSVLoader(
        file_path=file_path,
        csv_args={
            "delimiter": ",",
        },
        encoding='utf-8',
    )
    documents = []
    try:
        for doc in loader.lazy_load(): # 懒加载
            documents.append(doc)
        return documents
    except Exception as e:
        logger.error(f"[csv_loader] 加载CSV文件失败")
        raise e
