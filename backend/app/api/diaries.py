"""
日记 API 路由
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from datetime import datetime

from ..db.database import get_db
from ..models.models import Note
from ..schemas.diary import DiaryCreate, DiaryResponse, DiaryUpdate
from ..services.ai_service import ai_service

router = APIRouter(prefix="/diaries", tags=["日记"])


@router.post("/", response_model=DiaryResponse, status_code=status.HTTP_201_CREATED)
async def create_diary(
    diary_data: DiaryCreate,
    db: Session = Depends(get_db)
):
    """创建新日记（自动 AI 分析）"""
    # AI 分析内容
    analysis = await ai_service.analyze_diary(diary_data.content)
    
    # 创建日记
    note = Note(
        user_id=diary_data.user_id,
        content=diary_data.content,
        emotion=analysis["emotion"],
        emotion_score=analysis["emotion_score"],
        topics=str(analysis["themes"]),
        tags=str(analysis["tags"])
    )
    
    db.add(note)
    db.commit()
    db.refresh(note)
    
    return note


@router.get("/", response_model=List[DiaryResponse])
async def get_diaries(
    user_id: int,
    limit: int = 20,
    offset: int = 0,
    db: Session = Depends(get_db)
):
    """获取用户日记列表"""
    notes = db.query(Note).filter(
        Note.user_id == user_id
    ).order_by(
        Note.created_at.desc()
    ).offset(offset).limit(limit).all()
    
    return notes


@router.get("/{diary_id}", response_model=DiaryResponse)
async def get_diary(
    diary_id: int,
    db: Session = Depends(get_db)
):
    """获取单条日记详情"""
    diary = db.query(Diary).filter(Diary.id == diary_id).first()
    if not diary:
        raise HTTPException(status_code=404, detail="日记不存在")
    return diary


@router.put("/{diary_id}", response_model=DiaryResponse)
async def update_diary(
    diary_id: int,
    diary_data: DiaryUpdate,
    db: Session = Depends(get_db)
):
    """更新日记"""
    diary = db.query(Diary).filter(Diary.id == diary_id).first()
    if not diary:
        raise HTTPException(status_code=404, detail="日记不存在")
    
    if diary_data.content is not None:
        diary.content = diary_data.content
    if diary_data.is_important is not None:
        diary.is_important = diary_data.is_important
    
    db.commit()
    db.refresh(diary)
    return diary


@router.delete("/{diary_id}")
async def delete_diary(
    diary_id: int,
    db: Session = Depends(get_db)
):
    """删除日记"""
    diary = db.query(Diary).filter(Diary.id == diary_id).first()
    if not diary:
        raise HTTPException(status_code=404, detail="日记不存在")
    
    db.delete(diary)
    db.commit()
    return {"message": "删除成功"}
