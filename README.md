# InsightLog - AI 日记本

> 会思考的个人成长助手

## 项目结构

```
insight-log/
├── backend/                 # FastAPI 后端
│   ├── app/
│   │   ├── main.py         # 入口
│   │   ├── api/            # API 路由
│   │   ├── models/         # 数据模型
│   │   ├── services/       # 业务逻辑
│   │   ├── db/             # 数据库配置
│   │   └── config.py       # 配置
│   ├── requirements.txt
│   └── README.md
├── frontend/                # 微信小程序（待开发）
├── docs/                    # 文档
└── README.md
```

## 快速开始

### 后端启动

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

访问 http://localhost:8000/docs 查看 API 文档

## 核心功能

- ✅ 日记 CRUD
- ✅ AI 自动分类（情绪、主题）
- ✅ 智能洞察引擎
- ⏳ 周报生成
- ⏳ 定时推送
- ⏳ 微信小程序

## 技术栈

- 后端：FastAPI + PostgreSQL + Redis
- AI：快手云 LLM / OpenAI
- 前端：微信小程序（Taro）
- 部署：Docker + K8s
