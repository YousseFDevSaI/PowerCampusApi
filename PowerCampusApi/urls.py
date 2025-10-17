"""
URL configuration for PowerCampusApi project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.http import HttpResponse
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView

def api_documentation_index(request):
    """Custom API documentation index page"""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>PowerCampus API Documentation</title>
        <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                margin: 0;
                padding: 0;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
            }
            .container {
                background: white;
                border-radius: 15px;
                box-shadow: 0 20px 40px rgba(0,0,0,0.1);
                padding: 40px;
                max-width: 800px;
                width: 90%;
                text-align: center;
            }
            h1 {
                color: #333;
                margin-bottom: 10px;
                font-size: 2.5em;
            }
            .subtitle {
                color: #666;
                margin-bottom: 30px;
                font-size: 1.2em;
            }
            .docs-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
                gap: 20px;
                margin-top: 30px;
            }
            .doc-card {
                background: #f8f9fa;
                border-radius: 10px;
                padding: 25px;
                text-decoration: none;
                color: #333;
                transition: all 0.3s ease;
                border: 2px solid transparent;
            }
            .doc-card:hover {
                transform: translateY(-5px);
                box-shadow: 0 10px 25px rgba(0,0,0,0.1);
                border-color: #667eea;
            }
            .doc-card h3 {
                margin: 0 0 10px 0;
                color: #667eea;
            }
            .doc-card p {
                margin: 0;
                color: #666;
                font-size: 0.9em;
            }
            .api-info {
                margin-top: 30px;
                padding-top: 20px;
                border-top: 1px solid #eee;
            }
            .api-info h3 {
                color: #333;
                margin-bottom: 15px;
            }
            .api-info p {
                color: #666;
                margin: 10px 0;
                font-size: 0.95em;
            }
            .status-badge {
                display: inline-block;
                padding: 5px 12px;
                background: #28a745;
                color: white;
                border-radius: 20px;
                font-size: 0.8em;
                font-weight: bold;
                margin-left: 10px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 PowerCampus API</h1>
            <p class="subtitle">Comprehensive REST API for PowerCampus Management System</p>
            
            <div class="docs-grid">
                <a href="/api/docs/" class="doc-card">
                    <h3>📖 Swagger UI</h3>
                    <p>Interactive API documentation with try-it-out functionality</p>
                </a>
                <a href="/api/redoc/" class="doc-card">
                    <h3>📋 ReDoc</h3>
                    <p>Clean, responsive API documentation</p>
                </a>
                <a href="/api/schema/" class="doc-card">
                    <h3>🔧 OpenAPI Schema</h3>
                    <p>Raw OpenAPI 3.0 specification in JSON format</p>
                </a>
            </div>
            
            <div class="api-info">
                <h3>API Status <span class="status-badge">LIVE</span></h3>
                <p><strong>Base URL:</strong> http://localhost:8000</p>
                <p><strong>Version:</strong> 1.0.0</p>
                <p><strong>Authentication:</strong> Currently disabled for development</p>
                <p><strong>Available Endpoints:</strong> Student Management, General System Operations</p>
            </div>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html_content)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('student/', include('student.urls')),
    path('general/', include('general.urls')),
    
    # API Documentation URLs
    path('', api_documentation_index, name='api-docs-index'),
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
]
