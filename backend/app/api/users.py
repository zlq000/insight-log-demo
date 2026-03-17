"""
用户 API 路由
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import datetime
from typing import List, Optional

from ..db.database import get_db
from ..models.models import User, Note
from ..services.ai_service import ai_service

router = APIRouter(prefix="/users", tags=["用户"])


@router.post("/", summary="创建用户")
def create_user(nickname: str = "InsightLog 用户", db: Session = Depends(get_db)):
    user = User(nickname=nickname)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@router.get("/{user_id}", summary="获取用户信息")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    return user


@router.get("/{user_id}/stats", summary="获取用户统计")
def get_user_stats(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="用户不存在")
    
    # 统计数据
    total_notes = db.query(Note).filter(Note.user_id == user_id).count()
    total_words = db.query(Note).filter(
        Note.user_id == user_id
    ).with_entities(func.sum(func.length(Note.content))).scalar() or 0
    
    # 连续记录天数（简化版）
    recent_notes = db.query(Note).filter(
        Note.user_id == user_id
    ).order_by(Note.created_at.desc()).limit(30).all()
    
    consecutive_days = 0
    if recent_notes:
        from datetime import timedelta
        dates = set(n.created_at.date() for n in recent_notes)
        today = datetime.now().date()
        for i in range(365):
            if (today - timedelta(days=i)) in dates:
                consecutive_days += 1
            else:
                break
    
    return {
        "user_id": user_id,
        "total_notes": total_notes,
        "total_words": total_words,
        "consecutive_days": consecutive_days,
        "created_at": user.created_at
    }
