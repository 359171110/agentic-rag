from pathlib import Path
import shutil
import config
from utils import pdfs_to_markdowns

class DocumentManager:
    """
    文档管理器，负责 PDF 到 Markdown 的转换、文档切分、入库以及清理。
    """

    def __init__(self, rag_system):
        """
        初始化文档管理器。
        :param rag_system: 传入 RAGSystem 实例以进行数据库操作。
        """
        self.rag_system = rag_system
        self.markdown_dir = Path(config.MARKDOWN_DIR)
        self.markdown_dir.mkdir(parents=True, exist_ok=True) # 创建 Markdown 输出目录
        
    def add_documents(self, document_paths, progress_callback=None):
        """
        批量处理并添加文档。
        :param document_paths: 文档路径列表。
        :param progress_callback: 进度回调函数。
        :return: (成功添加数量, 跳过数量)
        """
        if not document_paths:
            return 0, 0
            
        # 确保 document_paths 是列表，并过滤掉无效后缀
        document_paths = [document_paths] if isinstance(document_paths, str) else document_paths
        document_paths = [p for p in document_paths if p and Path(p).suffix.lower() in [".pdf", ".md"]]
        
        if not document_paths:
            return 0, 0
            
        added = 0
        skipped = 0
            
        for i, doc_path in enumerate(document_paths):
            if progress_callback:
                progress_callback((i + 1) / len(document_paths), f"正在处理 {Path(doc_path).name}")
                
            doc_name = Path(doc_path).stem
            md_path = self.markdown_dir / f"{doc_name}.md"
            
            # 如果 Markdown 已存在，则跳过处理（实现简单排重）
            if md_path.exists():
                skipped += 1
                continue
                
            try:            
                # 1. 转换/复制到 Markdown
                if Path(doc_path).suffix.lower() == ".md":
                    shutil.copy(doc_path, md_path)
                else:
                    pdfs_to_markdowns(str(doc_path), overwrite=False)            
                
                # 2. 调用切分器生成父文档和子文档块
                parent_chunks, child_chunks = self.rag_system.chunker.create_chunks_single(md_path)
                
                if not child_chunks:
                    skipped += 1
                    continue
                
                # 3. 检查向量数据库集合状态
                collection = self.rag_system.vector_db.get_collection(self.rag_system.collection_name)
                if collection is None:
                    print(f"Error: Could not access vector collection {self.rag_system.collection_name}")
                    skipped += 1
                    continue
                
                # 4. 入库：子块存向量库，父块存持久化存储
                collection.add_documents(child_chunks)
                self.rag_system.parent_store.save_many(parent_chunks)
                
                added += 1
                
            except Exception as e:
                print(f"Error processing {doc_path}: {e}")
                skipped += 1
            
        return added, skipped
    
    def get_markdown_files(self):
        """
        获取当前知识库中的所有文件列表。
        """
        if not self.markdown_dir.exists():
            return []
        return sorted([p.name.replace(".md", ".pdf") for p in self.markdown_dir.glob("*.md")])
    
    def clear_all(self):
        """
        清空整个知识库：删除本地 Markdown、删除父文档存储、删除向量库集合。
        """
        if self.markdown_dir.exists():
            shutil.rmtree(self.markdown_dir)
            self.markdown_dir.mkdir(parents=True, exist_ok=True)
        
        self.rag_system.parent_store.clear_store()
        self.rag_system.vector_db.delete_collection(self.rag_system.collection_name)
        self.rag_system.vector_db.create_collection(self.rag_system.collection_name)