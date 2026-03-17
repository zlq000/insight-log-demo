"""
数据模型 - 日记、用户、标签等
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, Boolean, ForeignKey, Float
from sqlalchemy.orm import relationship
from datetime import datetime
from app.db.database import Base


class User(Base):
    """用户表"""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    nickname = Column(String(100), nullable=True)
    avatar = Column(String(500), nullable=True)
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    # 关联
    notes = relationship("Note", back_populates="user", cascade="all, delete-orphan")
    insights = relationship("Insight", back_populates="user", cascade="all, delete-orphan")


class Note(Base):
    """日记表"""
    __tablename__ = "notes"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    content = Column(Text, nullable=False)
    title = Column(String(200), nullable=True)
    
    # AI 分析结果
    emotion = Column(String(50))  # positive/negative/neutral/anxious/excited
    emotion_score = Column(Float)  # 0-1
    topics = Column(String(500))  # JSON 数组：["工作", "沟通", "成长"]
    tags = Column(String(500))  # 用户标签
    
    # 元数据
    is_private = Column(Boolean, default=True)
    word_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.now, index=True)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    # 关联
    user = relationship("User", back_populates="notes")


class Insight(Base):
    """AI 洞察表"""
    __tablename__ = "insights"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # 洞察类型
    insight_type = Column(String(50))  # pattern/alert/suggestion/achievement
    title = Column(String(200), nullable=False)
    content = Column(Text, nullable=False)
    
    # 元数据
    priority = Column(Integer, default=1)  # 1-5，5 最高
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=datetime.now)
    
    # 关联
    user = relationship("User", back_populates="insights")


class WeeklyReport(Base):
    """周报表"""
    __tablename__ = "weekly_reports"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    week_number = Column(Integer, nullable=False)  # 第几周
    year = Column(Integer, nullable=False)
    
    # 报告内容（JSON 格式）
    summary = Column(Text)  # JSON：记录数、字数、活跃天数
    emotion_data = Column(Text)  # JSON：情绪分布
    highlights = Column(Text)  # JSON：本周亮点
    suggestions = Column(Text)  # JSON：改进建议
    ai_message = Column(Text)  # AI 想说的话
    
    created_at = Column(DateTime, default=datetime.now)
