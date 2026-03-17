# InsightLog 部署指南

## 方案一：Render（推荐）⭐

### 步骤：
1. 访问 https://render.com 注册账号
2. 点击 "New +" → "Web Service"
3. 连接你的 GitHub 仓库（或上传代码）
4. 配置：
   - **Name**: insight-log-demo
   - **Region**: Singapore（离中国近）
   - **Branch**: main
   - **Root Directory**: backend
   - **Runtime**: Python 3
   - **Build Command**: pip install -r requirements.txt
   - **Start Command**: uvicorn app.main:app --host 0.0.0.0 --port $PORT
5. 环境变量添加：
   ```
   DATABASE_URL=sqlite:///./insight_log.db
   SECRET_KEY=your-secret-key-change-in-production
   LLM_PROVIDER=mock
   ```
6. 点击 "Create Web Service"
7. 等待部署完成（约 3-5 分钟）

**免费额度**: 每月 750 小时（约 31 天连续运行）

---

## 方案二：Railway

### 步骤：
1. 访问 https://railway.app 注册（用 GitHub 登录）
2. 点击 "New Project" → "Deploy from GitHub repo"
3. 选择你的仓库
4. 设置 Root Directory: backend
5. 添加环境变量（同上）
6. Railway 自动检测 Python 并部署

**免费额度**: 每月 $5 额度（够用）

---

## 方案三：Hugging Face Spaces（最简单）

### 步骤：
1. 访问 https://huggingface.co/spaces 注册
2. 点击 "Create new Space"
3. 配置：
   - **Space name**: insight-log-demo
   - **License**: MIT
   - **SDK**: Docker
4. 上传文件（或推送到 Git）
5. 自动部署

**免费额度**: 无限（但资源有限）

---

## 部署后访问

部署成功后你会得到类似这样的 URL：
- Render: `https://insight-log-demo.onrender.com`
- Railway: `https://insight-log-production.up.railway.app`
- HF Spaces: `https://huggingface.co/spaces/yourname/insight-log-demo`

API 文档地址：`https://你的域名/docs`

---

## 一键部署脚本（本地测试用）

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8001
```
