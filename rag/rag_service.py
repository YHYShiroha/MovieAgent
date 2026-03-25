"""
总结服务：用户提问后，系统会根据用户的提问和相关的文档内容，生成一个总结性的回答。
"""
from rag.vector_store import VectorStoreService
from utils.prompt_loader import load_rag_summarize_prompt
from model.factory import chat_model
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.documents import Document

class RagSummarizeService(object):
    def __init__(self):
        # 初始化向量数据库服务和检索器
        self.vector_store = VectorStoreService()
        self.retriever = self.vector_store.get_retriever()
        # 加载总结提示词模板
        self.prompt_text = load_rag_summarize_prompt()
        self.prompt_template = PromptTemplate.from_template(self.prompt_text)
        # 初始化聊天模型和RAG链
        self.model = chat_model
        self.chain = self._chain()
    
    def _chain(self):
        """
        构建RAG链：将提示词模板、聊天模型和输出解析器连接起来，形成一个完整的处理流程。
        Returns:
            RunnableSerializable: 一个可运行且可序列化的RAG链对象，能够接受输入并生成总结性的回答。
        """
        chain = self.prompt_template | self.model | StrOutputParser()
        return chain
    
    def retrieve_documents(self, query: str) -> list[Document]:
        """
        根据用户的提问进行检索，获取相关的文档内容。
        Args:
            query (str): 用户的提问文本
        Returns:
            list[Document]: 与提问相关的top-k个文档列表
        """
        return self.retriever.invoke(query)
    
    def rag_summarize(self, query: str) -> str:
        """
        生成总结性的回答：根据用户的提问调用检索函数获取相关文档，并将这些文档内容与提问一起输入到RAG链中，生成一个总结性的回答文本。
        Args:
            query (str): 用户的提问文本
        Returns:
            str: 生成的总结性回答文本
        """
        # 检索相关文档
        documents = self.retrieve_documents(query)
        # 文档处理
        context = ""
        for count, doc in enumerate(documents, start=1):
            context += f"参考资料-{count}:\n{doc.page_content}\n"
            context += f"来源: {doc.metadata.get('source', '未知来源')}\n\n"
        # 将检索到的文档内容作为输入，生成总结性回答
        result = self.chain.invoke({"query": query, "context": context})
        return result

if __name__ == "__main__":
    rag = RagSummarizeService()
    query = "有什么好看的美国电影？"
    result = rag.rag_summarize(query)
    print(result)