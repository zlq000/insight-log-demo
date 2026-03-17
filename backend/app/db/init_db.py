"""数据库初始化脚本"""
from database import engine, Base
from models import User, Note, Tag, Insight, WeeklyReport

def init_db():
    """创建所有表"""
    print("创建数据库表...")
    Base.metadata.create_all(bind=engine)
    print("✅ 数据库表创建成功")

if __name__ == "__main__":
    init_db()
