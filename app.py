#!/usr/bin/env python3
"""
OpenClaw Project Management System - Web Interface with Security and UI/UX Improvements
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
    """Add security headers to all responses"""
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
    response.headers['Content-Security-Policy'] = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; font-src 'self' data:; connect-src 'self';"
    response.headers['Referrer-Policy'] = 'strict-origin-when-cross-origin'
    response.headers['Permissions-Policy'] = 'geolocation=(), microphone=(), camera=()'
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

# Sample project data
projects = [
    {
        "id": "proj-001",
        "name": "OpenClaw Multi-Agent System",
        "type": "系統平台",
        "description": "多 Agent 自動化專案管理系統",
        "created_at": "2026-02-14T22:30:00Z",
        "updated_at": "2026-02-14T23:30:00Z",
        "status": "completed",
        "progress": 100,
        "priority": "high",
        "tags": ["multi-agent", "project-management", "automation"],
        "agents": {
            "master": {"status": "active", "progress": 100, "last_active": "2026-02-14T23:30:00Z"},
            "research": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:35:00Z"},
            "design": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:40:00Z"},
            "development": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:45:00Z"},
            "documentation": {"status": "completed", "progress": 100, "last_active": "2026-02-14T22:50:00Z"}
        },
        "documents": {
            "research": "完成研究文檔",
            "design": "完成設計文檔",
            "technical": "完成技術文檔",
            "final": "完成最終文檔"
        },
        "metrics": {
            "total_tasks": 25,
            "completed_tasks": 25,
            "in_progress_tasks": 0,
            "pending_tasks": 0
        }
    }
]

@app.route('/')
@rate_limit
def index():
    """首頁：項目列表（HTML）"""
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
        "timestamp": datetime.utcnow().isoformat()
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
        "version": "1.0.0",
        "environment": os.getenv('ENVIRONMENT', 'production')
    })

@app.route('/api/metrics')
@rate_limit
def api_metrics():
    """API：獲取系統指標"""
    total_projects = len(projects)
    total_progress = sum(p['progress'] for p in projects)
    avg_progress = total_progress / total_projects if total_projects > 0 else 0
    
    return jsonify({
        "success": True,
        "data": {
            "total_projects": total_projects,
            "average_progress": round(avg_progress, 2),
            "completed_projects": len([p for p in projects if p['status'] == 'completed']),
            "in_progress_projects": len([p for p in projects if p['status'] == 'in_progress']),
            "active_agents": len([a for p in projects for a in p['agents'].values() if a['status'] == 'active'])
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
    app.run(host='0.0.0.0', port=port, debug=True)
