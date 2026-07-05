"""迁移脚本：为 projects 表添加 retry_count 字段"""

import os
import sys

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.core.database import engine
from sqlalchemy import text

def add_retry_count_column():
    """为 projects 表添加 retry_count 字段"""
    print("开始迁移：添加 retry_count 字段...")
    
    try:
        with engine.connect() as conn:
            # 检查字段是否已存在
            result = conn.execute(text("PRAGMA table_info(projects)"))
            columns = [col[1] for col in result.fetchall()]
            
            if 'retry_count' in columns:
                print("✅ retry_count 字段已存在，无需迁移")
                return True
            
            # 添加字段
            conn.execute(text("ALTER TABLE projects ADD COLUMN retry_count INTEGER DEFAULT 0 NOT NULL"))
            conn.commit()
            
            print("✅ retry_count 字段添加成功")
            return True
            
    except Exception as e:
        print(f"❌ 迁移失败: {e}")
        return False

if __name__ == "__main__":
    add_retry_count_column()