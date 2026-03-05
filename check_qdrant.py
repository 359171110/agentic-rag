import os
import config
from qdrant_client import QdrantClient

def check_qdrant():
    print("-" * 50)
    print("🏥 Qdrant 数据库健康检查")
    print("-" * 50)
    
    # 1. 检查数据目录
    db_path = config.QDRANT_DB_PATH
    print(f"📂 数据库路径: {db_path}")
    if os.path.exists(db_path):
        print(f"✅ 目录已存在")
        # 检查目录下是否有文件
        try:
            files = os.listdir(db_path)
            print(f"📊 目录内容 ({len(files)} 个文件/文件夹): {files[:5]}...")
        except Exception as e:
            print(f"❌ 无法读取目录: {e}")
    else:
        print(f"❌ 目录不存在 (Qdrant 首次运行时会自动创建)")

    # 2. 尝试连接客户端
    print("\n🔌 正在尝试初始化客户端...")
    try:
        client = QdrantClient(path=db_path)
        print("✅ 客户端初始化成功")
        
        # 3. 检查集合
        print("\n📚 正在检查集合 (Collections)...")
        collections = client.get_collections()
        if not collections.collections:
            print("⚠️  当前没有集合")
        else:
            print(f"✅ 发现 {len(collections.collections)} 个集合:")
            for col in collections.collections:
                print(f"   - {col.name}")
                
        # 4. 尝试获取特定集合状态
        target_col = config.CHILD_COLLECTION
        if client.collection_exists(target_col):
            info = client.get_collection(target_col)
            print(f"\n🔍 集合 '{target_col}' 状态:")
            print(f"   - 向量数量: {info.points_count}")
            print(f"   - 状态: {info.status}")
        else:
            print(f"\n⚠️  集合 '{target_col}' 不存在")
            
    except Exception as e:
        print(f"\n❌ Qdrant 连接失败: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    check_qdrant()
