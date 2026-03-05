import os
import glob
import config
from qdrant_client import QdrantClient

def check_pdf_processing():
    print("-" * 50)
    print("📄 PDF 处理状态检查")
    print("-" * 50)
    
    # 1. 检查 markdown_docs 目录
    # PDF 处理的第一步是转换为 Markdown 并保存到这里
    md_dir = config.MARKDOWN_DIR
    print(f"📂 Markdown 输出目录: {md_dir}")
    if os.path.exists(md_dir):
        md_files = glob.glob(os.path.join(md_dir, "*.md"))
        print(f"✅ 找到 {len(md_files)} 个 Markdown 文件:")
        for f in md_files:
            size_kb = os.path.getsize(f) / 1024
            print(f"   - {os.path.basename(f)} ({size_kb:.1f} KB)")
    else:
        print("❌ 目录不存在 (说明没有 PDF 被成功转换)")
        
    # 2. 检查 parent_store 目录
    # 这是存储父文档块的地方
    parent_dir = config.PARENT_STORE_PATH
    print(f"\n📂 父文档存储目录: {parent_dir}")
    if os.path.exists(parent_dir):
        # ParentStore 使用 JSON 文件存储
        json_files = glob.glob(os.path.join(parent_dir, "*.json"))
        # 统计所有 JSON 中的条目数可能比较慢，这里只检查文件数
        print(f"✅ 找到 {len(json_files)} 个存储文件")
    else:
        print("❌ 目录不存在 (说明没有父文档块被存储)")

    # 3. 检查 Qdrant 向量数量
    # 这是最关键的一步，只有向量入库了，RAG 才能检索到
    print(f"\n🔌 检查向量数据库...")
    try:
        # 注意：如果主程序在运行，这里可能会因为文件锁失败
        # 我们只做只读检查，或者提示用户
        client = QdrantClient(path=config.QDRANT_DB_PATH)
        col_name = config.CHILD_COLLECTION
        
        if client.collection_exists(col_name):
            info = client.get_collection(col_name)
            count = info.points_count
            print(f"✅ 集合 '{col_name}' 状态:")
            print(f"   - 📊 当前向量总数: {count}")
            if count > 0:
                print("   🎉 说明已经有文档片段被成功向量化并存入数据库！")
            else:
                print("   ⚠️  向量库是空的 (文档可能转换成功但未入库)")
        else:
            print(f"❌ 集合 '{col_name}' 不存在")
            
    except Exception as e:
        print(f"⚠️  无法直接连接 Qdrant (可能主程序正在运行并锁定了数据库): {e}")
        print("💡 提示: 如果能在网页端看到文件列表，且问答正常，通常说明处理成功。")

if __name__ == "__main__":
    check_pdf_processing()
