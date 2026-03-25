"""
向量存储服务：负责初始化和管理Chroma向量数据库实例，提供接口用于存储和检索文本的向量表示。
"""
from langchain_chroma import Chroma
from langchain_core.documents import Document
from utils.config_handler import chroma_config
from utils.tools import get_abs_path
from utils.file_handler import csv_loader, listdir_with_allowed_type, get_file_md5_hex
from utils.logger_handler import logger
from model.factory import embedding_model
import os

class VectorStoreService:
    def __init__(self):
        # 初始化Chroma向量数据库实例
        self.vector_store = Chroma(
            collection_name=chroma_config["collection_name"],
            embedding_function=embedding_model,
            persist_directory=get_abs_path(chroma_config["persist_directory"]),
        )
    
    def get_retriever(self):
        """
        获取Chroma向量数据库的检索器，用于根据查询文本检索相关的向量表示。
        Returns:
            ChromaRetriever: Chroma向量数据库的检索器实例，用于执行向量检索操作。
        """
        return self.vector_store.as_retriever(search_kwargs={"k": chroma_config["top-k"]})
    
    def load_document(self):
        """
        读取数据文件夹中的文件，转为向量存入Chroma数据库中。
        md5校验 -> loader -> embedding -> 存入数据库
        """

        def check_md5(md5_str: str) -> bool:
            """
            检查给定的MD5字符串是否已经存在于MD5存储文件中，用于判断文件是否已经处理过。
            Args:
                md5_str (str): 要检查的MD5字符串
            Returns:
                bool: 如果MD5字符串已经存在，返回True；否则返回False
            """
            if not os.path.exists(get_abs_path(chroma_config["md5_hex_store"])):
                # 创建文件
                open(get_abs_path(chroma_config["md5_hex_store"]), "w", encoding="utf-8").close()
                return False
            
            with open(get_abs_path(chroma_config["md5_hex_store"]), "r", encoding="utf-8") as f:
                for line in f.readlines():
                    if line.strip() == md5_str: # 如果md5值已经存在，说明文件已经处理过了，注意去掉换行符
                        return True
                return False
        
        def save_md5_hex(md5_str: str):
            """
            存储MD5字符串到MD5存储文件中，用于记录已经处理过的文件的MD5值。
            Args:
                md5_str (str): 要存储的MD5字符串
            """
            with open(get_abs_path(chroma_config["md5_hex_store"]), "a", encoding="utf-8") as f:
                f.write(md5_str + "\n")

        def get_file_documents(read_path: str):
            """
            根据文件路径读取文件内容并转换为文档对象列表，支持不同类型的文件格式。
            Args:
                read_path (str): 要读取的文件的路径
            Returns:
                list: 包含文件内容的文档对象列表
            """
            # 后续可以添加更多的文件类型支持，目前先支持csv文件
            if read_path.endswith("csv"):
                return csv_loader(read_path)
            
            return []
        
        allowed_files_path = listdir_with_allowed_type(
            get_abs_path(chroma_config["data_path"]),
            allowed_types=tuple(chroma_config["allow_knowledge_file_type"])
        )

        for path in allowed_files_path:
            # 获取 md5 值
            md5_hex = get_file_md5_hex(path)
            # 检查 md5 值是否已经存在
            if check_md5(md5_hex):
                logger.info(f"[load_document] 文件已处理过，跳过: {path}")
                continue

            try:
                documents: list[Document] = get_file_documents(path)
                
                if not documents:
                    logger.warning(f"[load_document] 没有从文件中提取到任何文档: {path}")
                    continue

                # 存入数据库
                self.vector_store.add_documents(documents)

                # 保存 md5 值
                save_md5_hex(md5_hex)

                logger.info(f"[load_document] 成功处理文件: {path}")
            
            except Exception as e:
                # exc_info=True 参数会在日志中包含完整的异常堆栈信息，方便调试和排查问题
                logger.error(f"[load_document] 处理文件失败: {path}, 错误信息: {e}", exc_info=True)
                continue

if __name__ == "__main__":
    vector_store_service = VectorStoreService()
    vector_store_service.load_document()
    retriever = vector_store_service.get_retriever()
    result = retriever.invoke("中国电影")
    for count, doc in enumerate(result, start=1):
        print("-"*10 + f"检索内容-{count}" + "-"*10)
        print(doc.page_content)
        print("-"*10 + f"检索元数据-{count}" + "-"*10)
        print(doc.metadata)
