"""
AI 分析服务
负责日记的情绪分析、自动分类、洞察生成
"""
import json
from typing import Dict, List, Optional
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from sqlalchemy import func, desc

from ..models.models import Note, Insight, User
from ..config import settings


class AIService:
    """AI 分析服务"""
    
    def __init__(self):
        self.llm_provider = settings.LLM_PROVIDER
    
    async def analyze_diary(self, content: str) -> Dict:
        """
        分析日记内容
        返回：情绪、主题、标签、关键词
        """
        prompt = f"""
请分析以下日记内容，返回 JSON 格式：

日记内容：
{content}

请返回：
{{
    "emotion": "积极/消极/中性/焦虑/兴奋/平静",
    "emotion_score": 0.8,  // 0-1 之间
    "themes": ["工作", "生活"],  // 最多 3 个主题
    "tags": ["#沟通", "#团队"],  // 最多 5 个标签
    "keywords": ["关键词 1", "关键词 2"],  // 最多 5 个关键词
    "is_important": true,  // 是否重要
    "summary": "一句话总结"  // 50 字以内
}}
"""
        # TODO: 调用 LLM API
        # 这里先返回 mock 数据
        return {
            "emotion": "积极",
            "emotion_score": 0.75,
            "themes": ["工作", "成长"],
            "tags": ["#沟通", "#团队", "#感悟"],
            "keywords": ["沟通", "期望", "团队"],
            "is_important": True,
            "summary": "关于沟通中期望重要性的感悟"
        }
    
    async def generate_insight(self, user_id: int, db: Session) -> Optional[Insight]:
        """
        为用户生成洞察
        分析最近 7 天的日记，发现问题模式
        """
        # 获取最近 7 天的日记
        seven_days_ago = datetime.now() - timedelta(days=7)
        notes = db.query(Note).filter(
            Note.user_id == user_id,
            Note.created_at >= seven_days_ago
        ).order_by(desc(Note.created_at)).all()
        
        if len(notes) < 3:
            return None  # 日记太少，无法生成洞察
        
        # 统计情绪分布
        emotions = [n.emotion for n in notes]
        emotion_counts = {}
        for e in emotions:
            emotion_counts[e] = emotion_counts.get(e, 0) + 1
        
        # 统计高频标签
        all_tags = []
        for n in notes:
            all_tags.extend(n.tags or [])
        tag_counts = {}
        for t in all_tags:
            tag_counts[t] = tag_counts.get(t, 0) + 1
        
        # 找出高频问题词
        problem_keywords = ["熬夜", "焦虑", "压力", "累", "烦", "担心", "害怕"]
        problem_count = sum(1 for n in notes if any(kw in n.content for kw in problem_keywords))
        
        # 生成洞察内容
        insights = []
        
        # 情绪洞察
        if emotion_counts.get("消极", 0) > len(diaries) * 0.4:
            insights.append({
                "type": "emotion_warning",
                "title": "情绪提醒",
                "content": f"这周你有 {emotion_counts['消极']} 次消极情绪记录，要不要聊聊？",
                "priority": "high"
            })
        
        # 问题模式洞察
        if problem_count >= 3:
            insights.append({
                "type": "pattern_detected",
                "title": "发现模式",
                "content": f"这周你 {problem_count} 次提到负面词汇，可能压力有点大",
                "priority": "medium"
            })
        
        # 积极鼓励
        positive_count = emotion_counts.get("积极", 0)
        if positive_count >= 3:
            insights.append({
                "type": "encouragement",
                "title": "做得好！",
                "content": f"这周你有 {positive_count} 次积极情绪，继续保持！",
                "priority": "low"
            })
        
        # 高频话题
        if tag_counts:
            top_tag = max(tag_counts.items(), key=lambda x: x[1])
            insights.append({
                "type": "topic_focus",
                "title": "关注重点",
                "content": f"#{top_tag[0]} 是你本周提到最多的话题 ({top_tag[1]}次)",
                "priority": "low"
            })
        
        if not insights:
            return None
        
        # 保存洞察
        insight = Insight(
            user_id=user_id,
            insight_type=insights[0]["type"],
            title=insights[0]["title"],
            content=insights[0]["content"],
            priority=insights[0]["priority"],
            metadata=json.dumps({
                "all_insights": insights,
                "note_count": len(notes),
                "emotion_distribution": emotion_counts,
                "top_tags": sorted(tag_counts.items(), key=lambda x: x[1], reverse=True)[:5]
            })
        )
        
        db.add(insight)
        db.commit()
        db.refresh(insight)
        
        return insight
    
    async def generate_weekly_report(self, user_id: int, db: Session) -> Dict:
        """
        生成周报
        """
        # 获取本周日记
        now = datetime.now()
        week_start = now - timedelta(days=now.weekday())
        week_start = week_start.replace(hour=0, minute=0, second=0, microsecond=0)
        
        notes = db.query(Note).filter(
            Note.user_id == user_id,
            Note.created_at >= week_start
        ).all()
        
        if not notes:
            return {"error": "本周暂无记录"}
        
        # 统计数据
        total_count = len(notes)
        total_words = sum(len(n.content) for n in notes)
        active_days = len(set(d.created_at.date() for d in diaries))
        
        # 情绪分布
        emotions = [n.emotion for n in notes]
        emotion_counts = {}
        for e in emotions:
            emotion_counts[e] = emotion_counts.get(e, 0) + 1
        
        # 高频标签
        all_tags = []
        for n in notes:
            all_tags.extend(n.tags or [])
        tag_counts = {}
        for t in all_tags:
            tag_counts[t] = tag_counts.get(t, 0) + 1
        top_tags = sorted(tag_counts.items(), key=lambda x: x[1], reverse=True)[:5]
        
        # 生成 AI 总结
        prompt = f"""
根据用户本周日记数据，生成周报总结：
- 记录数：{total_count}
- 总字数：{total_words}
- 活跃天数：{active_days}
- 情绪分布：{emotion_counts}
- 高频话题：{top_tags}

请用温暖、鼓励的语气写一段 100 字左右的周总结。
"""
        # TODO: 调用 LLM
        
        return {
            "week_start": week_start.strftime("%Y-%m-%d"),
            "week_end": now.strftime("%Y-%m-%d"),
            "total_count": total_count,
            "total_words": total_words,
            "active_days": active_days,
            "emotion_distribution": emotion_counts,
            "top_tags": top_tags,
            "ai_summary": "这周你记录了很多有价值的思考，特别是在工作和成长方面。继续保持记录的习惯，它会帮你更好地认识自己。"
        }


# 全局实例
ai_service = AIService()
