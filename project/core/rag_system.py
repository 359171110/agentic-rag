import uuid
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
import config
from db.vector_db_manager import VectorDbManager
from db.parent_store_manager import ParentStoreManager
from document_chunker import DocumentChuncker
from rag_agent.tools import ToolFactory
from rag_agent.graph import create_agent_graph

class RAGSystem:
    """
    RAG 系统核心类，负责协调向量库、存储、切分器和 Agent 图。
    """
    
    def __init__(self, collection_name=config.CHILD_COLLECTION):
        """
        初始化 RAG 系统，设置各组件实例。
        :param collection_name: 向量数据库中使用的集合名称。
        """
        self.collection_name = collection_name
        self.vector_db = VectorDbManager()
        self.parent_store = ParentStoreManager()
        self.chunker = DocumentChuncker()
        self.agent_graph = None
        self.thread_id = str(uuid.uuid4()) # 为当前会话生成唯一的线程 ID
        self.recursion_limit = 50 # 设置 LangGraph 的最大递归限制
        
    def initialize(self):
        """
        初始化系统环境：创建集合、配置 LLM、构建 Agent 图。
        """
        self.vector_db.create_collection(self.collection_name)
        collection = self.vector_db.get_collection(self.collection_name)
        
        # 根据配置选择 LLM 提供商 (阿里云 Qwen 或本地 Ollama)
        if hasattr(config, "LLM_PROVIDER") and config.LLM_PROVIDER == "qwen":
            print(f"🚀 Initializing Qwen (DashScope) Model: {config.LLM_MODEL}")
            llm = ChatOpenAI(
                model=config.LLM_MODEL,
                temperature=config.LLM_TEMPERATURE,
                api_key=config.QWEN_API_KEY,
                base_url=config.QWEN_BASE_URL
            )
        else:
            print(f"🦙 Initializing Ollama Model: {config.LLM_MODEL}")
            llm = ChatOllama(model=config.LLM_MODEL, temperature=config.LLM_TEMPERATURE)
            
        # 准备工具并编译 Agent 执行图
        tools = ToolFactory(collection).create_tools()
        self.agent_graph = create_agent_graph(llm, tools)
        
    def get_config(self):
        """
        获取 LangGraph 执行配置。
        """
        return {"configurable": {"thread_id": self.thread_id}, "recursion_limit": self.recursion_limit}
    
    def reset_thread(self):
        """
        重置当前对话线程，清空历史记录并生成新 ID。
        """
        try:
            self.agent_graph.checkpointer.delete_thread(self.thread_id)
        except Exception as e:
            print(f"Warning: Could not delete thread {self.thread_id}: {e}")
        self.thread_id = str(uuid.uuid4())