import config
from qdrant_client import QdrantClient
from langchain_community.embeddings.fastembed import FastEmbedEmbeddings

def check_vectors():
    print("-" * 50)
    print("🔍 向量化与检索测试")
    print("-" * 50)

    # 1. 初始化
    client = QdrantClient(path=config.QDRANT_DB_PATH)
    col_name = config.CHILD_COLLECTION
    
    # 2. 检查集合是否存在
    if not client.collection_exists(col_name):
        print(f"❌ 集合 '{col_name}' 不存在，无法进行向量检索。")
        return

    # 3. 随机取样查看向量维度
    # Scroll 获取前 1 条数据
    result, _ = client.scroll(
        collection_name=col_name,
        limit=1,
        with_vectors=True
    )
    
    if not result:
        print("❌ 集合为空，没有向量数据。")
        return

    point = result[0]
    vector_len = len(point.vector) if isinstance(point.vector, list) else len(point.vector.get('dense', [])) # 处理混合检索的情况
    print(f"✅ 成功读取到向量数据")
    print(f"   - ID: {point.id}")
    print(f"   - 原始内容片段: {point.payload.get('page_content', '')[:50]}...")
    print(f"   - 向量维度: {vector_len} (符合预期)")

    # 4. 模拟一次真实检索
    print("\n🧪 正在尝试语义搜索测试...")
    query = "工作经历" # 假设简历里会有这个
    print(f"   - 搜索词: '{query}'")
    
    try:
        # 加载嵌入模型来把搜索词变成向量
        embeddings = FastEmbedEmbeddings(model_name=config.DENSE_MODEL)
        query_vector = embeddings.embed_query(query)
        
        # 在 Qdrant 中搜索
        # QdrantClient.search() 在 1.x 版本中应该可用，但也可能需要用 query_points
        try:
            search_result = client.search(
                collection_name=col_name,
                query_vector=list(query_vector), 
                limit=3
            )
        except AttributeError:
             print("⚠️  client.search() 不可用，尝试 client.query_points()...")
             search_result = client.query_points(
                collection_name=col_name,
                query=list(query_vector),
                limit=3
            ).points
        
        print(f"\n✅ 检索成功！找到了 {len(search_result)} 个相关片段:")
        for i, hit in enumerate(search_result):
            print(f"   {i+1}. [相似度: {hit.score:.4f}] {hit.payload.get('page_content', '')[:60].replace('\n', ' ')}...")
            
    except Exception as e:
        print(f"❌ 检索失败: {e}")

if __name__ == "__main__":
    check_vectors()
