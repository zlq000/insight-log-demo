"""
洞察 API 路由
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from ..db.database import get_db
from ..models.models import Insight, Note
from ..services.ai_service import ai_service

router = APIRouter(prefix="/insights", tags=["洞察"])


@router.get("/user/{user_id}", summary="获取用户洞察列表")
def get_user_insights(user_id: int, limit: int = 10, db: Session = Depends(get_db)):
    insights = db.query(Insight).filter(
        Insight.user_id == user_id
    ).order_by(Insight.created_at.desc()).limit(limit).all()
    return insights


@router.post("/user/{user_id}/generate", summary="生成用户洞察")
async def generate_insight(user_id: int, db: Session = Depends(get_db)):
    """手动触发洞察生成"""
    insight = await ai_service.generate_insight(user_id, db)
    if not insight:
        return {"message": "暂无足够数据生成洞察", "data": None}
    return {"message": "洞察生成成功", "data": insight}


@router.get("/weekly-report/{user_id}", summary="获取周报")
async def get_weekly_report(user_id: int, db: Session = Depends(get_db)):
    """获取用户周报"""
    report = await ai_service.generate_weekly_report(user_id, db)
    return report
