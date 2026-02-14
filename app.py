#!/usr/bin/env python3
"""
OpenClaw Project Management System - Web Interface
"""

from flask import Flask, render_template, jsonify
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

projects = [
    {
        "id": "proj-001",
        "name": "OpenClaw Multi-Agent System",
        "type": "系統平台",
        "description": "多 Agent 自動化專案管理系統",
        "created_at": "2026-02-14T22:30:00Z",
        "status": "completed",
        "progress": 100,
        "agents": {
            "master": {"status": "active", "progress": 100},
            "research": {"status": "completed", "progress": 100},
            "design": {"status": "completed", "progress": 100},
            "development": {"status": "completed", "progress": 100},
            "documentation": {"status": "completed", "progress": 100}
        }
    }
]

@app.route('/')
def index():
    """首頁：項目列表"""
    return jsonify({"message": "OpenClaw Project Management System", "projects": projects, "total": len(projects)})

@app.route('/api/projects')
def api_projects():
    """API：獲取所有項目"""
    return jsonify({"projects": projects, "total": len(projects)})

@app.route('/health')
def health():
    """健康檢查"""
    return jsonify({"status": "ok", "timestamp": datetime.utcnow().isoformat()})

if __name__ == '__main__':
    port = int(os.getenv('PORT', 3002))
    app.run(host='0.0.0.0', port=port, debug=True)
