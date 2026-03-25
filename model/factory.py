"""
模型工厂模块：所有模型的生成都通过工厂模式来实现，方便后续扩展和维护。
"""
from abc import ABC, abstractmethod
from typing import Optional
from langchain_core.embeddings import Embeddings
from langchain_core.language_models.chat_models import BaseChatModel
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_community.embeddings.dashscope import DashScopeEmbeddings
from utils.config_handler import rag_config
from utils.tools import DASHSCOPE_API_KEY

class BaseModelFactory(ABC):
    @abstractmethod
    def generator(self) -> Optional[Embeddings | BaseChatModel]:
        """
        Returns:
            Optional[Embeddings | BaseChatModel]: 返回一个Embeddings实例或BaseChatModel实例，或者返回None。
        """
        pass

class ChatModelFactory(BaseModelFactory):
    def generator(self) -> ChatTongyi:
        """
        生成一个对话模型实例
        Returns:
            ChatTongyi: 返回一个ChatTongyi实例。
        """
        return ChatTongyi(
            model=rag_config["chat_model_name"],
            api_key=DASHSCOPE_API_KEY,
        )

class EmbeddingFactory(BaseModelFactory):
    def generator(self) -> DashScopeEmbeddings:
        """
        生成一个嵌入模型实例
        Returns:
            DashScopeEmbeddings: 返回一个DashScopeEmbeddings实例。
        """
        return DashScopeEmbeddings(
            model=rag_config["embedding_model_name"],
            dashscope_api_key=DASHSCOPE_API_KEY,
        )
    
chat_model = ChatModelFactory().generator()
embedding_model = EmbeddingFactory().generator()