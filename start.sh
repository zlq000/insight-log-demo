#!/bin/bash
# InsightLog 快速启动脚本

set -e

echo "🚀 启动 InsightLog Demo..."

cd "$(dirname "$0")/backend"

# 安装依赖
echo "📦 安装依赖..."
pip install -q -r requirements.txt

# 启动服务
echo "🌐 启动 API 服务..."
echo "访问 http://localhost:8000/docs 查看 API 文档"
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
