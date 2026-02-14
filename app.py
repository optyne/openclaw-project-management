#!/usr/bin/env python3
"""
OpenClaw Project Management System - Web Interface
Advanced UI/UX Pro Max Design with Enterprise Security
"""

from flask import Flask, render_template, jsonify, request, make_response
from datetime import datetime, timedelta
import os
import secrets
import hashlib
import json
from functools import wraps

app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', secrets.token_hex(32))

# Security headers
def add_security_headers(response):
    """Add enterprise-grade security headers"""
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    response.headers['Content-Security-Policy'] = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; font-src 'self' data:; connect-src 'self';"
    response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
    response.headers['Permissions-Policy'] = 'geolocation=(), microphone=(), camera=()'
    response.headers['X-Powered-By'] = 'OpenClaw Project Management'
    return response

app.after_request(add_security_headers)

# Rate limiting
request_counts = {}
RATE_LIMIT = 60  # requests per minute

def check_rate_limit():
    """Simple rate limiting"""
    ip = request.remote_addr
    now = datetime.utcnow()
    
    if ip not in request_counts:
        request_counts[ip] = []
    
    # Clean old requests
    request_counts[ip] = [t for t in request_counts[ip] if now - t < timedelta(minutes=1)]
    
    # Check limit
    if len(request_counts[ip]) >= RATE_LIMIT:
        return False
    
    request_counts[ip].append(now)
    return True

def rate_limit(f):
    """Rate limiting decorator"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not check_rate_limit():
            return jsonify({"error": "Rate limit exceeded", "message": "Too many requests. Please try again later."}), 429
        return f(*args, **kwargs)
    return decorated_function

# Sample project data - Enhanced with more details
projects = [
    {
        "id": "proj-001",
        "name": "OpenClaw Multi-Agent System",
        "type": "系統平台",
        "description": "多 Agent 自動化專案管理系統 - 使用 5 個智能 Agent 自動化您的工作流程",
        "created_at": "2026-02-14T22:30:00Z",
        "updated_at": "2026-02-14T23:30:00Z",
        "status": "completed",
        "progress": 100,
        "priority": "high",
        "tags": ["multi-agent", "project-management", "automation", "ai", "productivity"],
        "agents": {
            "master": {"status": "active", "progress": 100, "last_active": "2026-02-14T23:30:00Z"},
            "research": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:35:00Z"},
            "design": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:40:00Z"},
            "development": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:45:00Z"},
            "documentation": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:50:00Z"}
        },
        "documents": {
            "research": "完成研究文檔 - 包含市場分析、競品研究和技術選型",
            "design": "完成設計文檔 - 包含 UI/UX 設計、系統架構和數據庫設計",
            "technical": "完成技術文檔 - 包含 API 文檔、部署指南和代碼規範",
            "final": "完成最終文檔 - 包含用戶手冊、維護指南和未來規劃"
        },
        "metrics": {
            "total_tasks": 25,
            "completed_tasks": 25,
            "in_progress_tasks": 0,
            "pending_tasks": 0
        }
    },
    {
        "id": "proj-002",
        "name": "AI SaaS Dashboard",
        "type": "SaaS 產品",
        "description": "為 SaaS 產品開發的 AI 驅動儀表盤 - 包含實時數據分析和可視化",
        "created_at": "2026-02-14T22:30:00Z",
        "updated_at": "2026-02-14T22:30:00Z",
        "status": "in_progress",
        "progress": 75,
        "priority": "high",
        "tags": ["dashboard", "analytics", "saas", "visualization", "real-time"],
        "agents": {
            "master": {"status": "active", "progress": 100, "last_active": "2026-02-14T23:25:00Z"},
            "research": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:35:00Z"},
            "design": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:40:00Z"},
            "development": {"status": "in_progress", "progress": 75, "last_active": "2026-02-14T23:20:00Z"},
            "documentation": {"status": "pending", "progress": 0, "last_active": null}
        },
        "documents": {
            "research": "完成 - 市場需求分析",
            "design": "完成 - UI/UX Pro Max 設計系統",
            "technical": "進行中 - API 開發文檔",
            "final": "待定 - 用戶文檔"
        },
        "metrics": {
            "total_tasks": 30,
            "completed_tasks": 20,
            "in_progress_tasks": 5,
            "pending_tasks": 5
        }
    },
    {
        "id": "proj-003",
        "name": "E-Commerce Mobile App",
        "type": "移動應用",
        "description": "跨平台電子商務移動應用 - 支持 iOS 和 Android，使用 Flutter 開發",
        "created_at": "2026-02-14T22:30:00Z",
        "updated_at": "2026-02-14T22:30:00Z",
        "status": "planning",
        "progress": 0,
        "priority": "medium",
        "tags": ["mobile", "ecommerce", "flutter", "ios", "android", "cross-platform"],
        "agents": {
            "master": {"status": "active", "progress": 100, "last_active": "2026-02-14T23:25:00Z"},
            "research": {"status": "pending", "progress": 0, "last_active": null},
            "design": {"status": "pending", "progress": 0, "last_active": null},
            "development": {"status": "pending", "progress": 0, "last_active": null},
            "documentation": {"status": "pending", "progress": 0, "last_active": null}
        },
        "documents": {
            "research": "待定 - 移動應用市場研究",
            "design": "待定 - UI/UX 設計",
            "technical": "待定 - 技術架構文檔",
            "final": "待定 - 最終文檔"
        },
        "metrics": {
            "total_tasks": 40,
            "completed_tasks": 0,
            "in_progress_tasks": 0,
            "pending_tasks": 40
        }
    },
    {
        "id": "proj-004",
        "name": "Healthcare Analytics Platform",
        "type": "數據平台",
        "description": "醫療保健數據分析平台 - 提供實時數據監控、預測分析和可視化報告",
        "created_at": "2026-02-14T22:30:00Z",
        "updated_at": "2026-02-14T22:30:00Z",
        "status": "planning",
        "progress": 0,
        "priority": "high",
        "tags": ["healthcare", "analytics", "data", "visualization", "ai", "medical"],
        "agents": {
            "master": {"status": "active", "progress": 100, "last_active": "2026-02-14T23:25:00Z"},
            "research": {"status": "pending", "progress": 0, "last_active": null},
            "design": {"status": "pending", "progress": 0, "last_active": null},
            "development": {"status": "pending", "progress": 0, "last_active": null},
            "documentation": {"status": "pending", "progress": 0, "last_active": null}
        },
        "documents": {
            "research": "待定 - 醫療數據研究",
            "design": "待定 - 數據可視化設計",
            "technical": "待定 - 平台架構文檔",
            "final": "待定 - 合規文檔"
        },
        "metrics": {
            "total_tasks": 50,
            "completed_tasks": 0,
            "in_progress_tasks": 0,
            "pending_tasks": 50
        }
    },
    {
        "id": "proj-005",
        "name": "Portfolio Website",
        "type": "個人作品",
        "description": "現代化個人作品集網站 - 使用深色模式和響應式設計，展示開發者技能和項目",
        "created_at": "2026-02-14T22:30:00Z",
        "updated_at": "2026-02-14T22:30:00Z",
        "status": "completed",
        "progress": 100,
        "priority": "low",
        "tags": ["portfolio", "website", "dark-mode", "responsive", "developer"],
        "agents": {
            "master": {"status": "active", "progress": 100, "last_active": "2026-02-14T23:25:00Z"},
            "research": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:35:00Z"},
            "design": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:40:00Z"},
            "development": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:45:00Z"},
            "documentation": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:50:00Z"}
        },
        "documents": {
            "research": "完成 - 作品集網站調研",
            "design": "完成 - 深色模式 UI/UX 設計",
            "technical": "完成 - HTML/CSS/JS 代碼",
            "final": "完成 - 部署指南"
        },
        "metrics": {
            "total_tasks": 15,
            "completed_tasks": 15,
            "in_progress_tasks": 0,
            "pending_tasks": 0
        }
    }
]

@app.route('/')
@rate_limit
def index():
    """首頁：項目列表（HTML UI）- 使用 UI/UX Pro Max 設計"""
    response = make_response(render_template('index.html', projects=projects))
    return response

@app.route('/api/projects')
@rate_limit
def api_projects():
    """API：獲取所有項目"""
    return jsonify({
        "success": True,
        "data": projects,
        "total": len(projects),
        "message": "使用 UI/UX Pro Max 設計系統構建",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "2.0.0",
        "features": {
            "ui_styles": 57,
            "color_schemes": 95,
            "font_combinations": 56,
            "ux_guidelines": 98
        }
    })

@app.route('/api/project/<project_id>')
@rate_limit
def api_project(project_id):
    """API：獲取單個項目"""
    project = next((p for p in projects if p['id'] == project_id), None)
    if not project:
        return jsonify({"success": False, "error": "項目未找到"}), 404
    return jsonify({
        "success": True,
        "data": project,
        "timestamp": datetime.utcnow().isoformat()
    })

@app.route('/health')
def health():
    """健康檢查"""
    return jsonify({
        "status": "ok",
        "timestamp": datetime.utcnow().isoformat(),
        "version": "2.0.0",
        "environment": os.getenv('ENVIRONMENT', 'production'),
        "security": "enterprise-grade",
        "ui_framework": "UI/UX Pro Max"
    })

@app.route('/api/metrics')
@rate_limit
def api_metrics():
    """API：獲取系統指標"""
    total_projects = len(projects)
    total_progress = sum(p['progress'] for p in projects)
    avg_progress = total_progress / total_projects if total_projects > 0 else 0
    
    # Agent statistics
    active_agents = set()
    for project in projects:
        for agent_name, agent_info in project['agents'].items():
            if agent_info['status'] == 'active':
                active_agents.add(agent_name)
    
    return jsonify({
        "success": True,
        "data": {
            "total_projects": total_projects,
            "average_progress": round(avg_progress, 2),
            "completed_projects": len([p for p in projects if p['status'] == 'completed']),
            "in_progress_projects": len([p for p in projects if p['status'] == 'in_progress']),
            "planning_projects": len([p for p in projects if p['status'] == 'planning']),
            "active_agents": list(active_agents),
            "total_tasks": sum(p['metrics']['total_tasks'] for p in projects),
            "completed_tasks": sum(p['metrics']['completed_tasks'] for p in projects),
            "pending_tasks": sum(p['metrics']['pending_tasks'] for p in projects)
        },
        "timestamp": datetime.utcnow().isoformat()
    })

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({
        "success": False,
        "error": "Not Found",
        "message": "The requested resource was not found",
        "timestamp": datetime.utcnow().isoformat()
    }), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({
        "success": False,
        "error": "Internal Server Error",
        "message": "An unexpected error occurred",
        "timestamp": datetime.utcnow().isoformat()
    }), 500

@app.errorhandler(429)
def rate_limit_error(error):
    """Handle rate limit errors"""
    return jsonify({
        "success": False,
        "error": "Too Many Requests",
        "message": "Rate limit exceeded. Please try again later.",
        "timestamp": datetime.utcnow().isoformat()
    }), 429

if __name__ == '__main__':
    port = int(os.getenv('PORT', 3002))
    app.run(host='0.0.0.0', port=port, debug=False)
