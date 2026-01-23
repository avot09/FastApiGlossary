import json
import sys
from pathlib import Path

current_dir = Path(__file__).parent
project_dir = current_dir.parent
sys.path.insert(0, str(project_dir))

from fastapi.openapi.utils import get_openapi

try:
    from src.main import app
except ImportError:
    from fastapi import FastAPI
    app = FastAPI(title="API", version="1.0.0")

def generate_openapi_spec():
    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
    )
    
    docs_dir = Path("docs")
    docs_dir.mkdir(exist_ok=True)
    
    spec_path = docs_dir / "openapi.json"
    with open(spec_path, "w", encoding="utf-8") as f:
        json.dump(openapi_schema, f, ensure_ascii=False, indent=2)
    
    print(f"OpenAPI спецификация сохранена в {spec_path}")
    return openapi_schema

def generate_static_html():
    html_template = '''<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>API Документация</title>
    <link rel="stylesheet" type="text/css" href="https://unpkg.com/swagger-ui-dist@4.5.0/swagger-ui.css">
</head>
<body>
    <div id="swagger-ui"></div>
    <script src="https://unpkg.com/swagger-ui-dist@4.5.0/swagger-ui-bundle.js"></script>
    <script src="https://unpkg.com/swagger-ui-dist@4.5.0/swagger-ui-standalone-preset.js"></script>
    <script>
        window.onload = function() {
            const ui = SwaggerUIBundle({
                url: "./openapi.json",
                dom_id: '#swagger-ui',
                presets: [
                    SwaggerUIBundle.presets.apis,
                    SwaggerUIBundle.SwaggerUIStandalonePreset
                ],
                layout: "StandaloneLayout"
            });
            window.ui = ui;
        }
    </script>
</body>
</html>'''
    
    html_path = Path("docs") / "index.html"
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(html_template)
    
    print(f"HTML документация сохранена в {html_path}")

if __name__ == "__main__":
    print("Генерация документации...")
    generate_openapi_spec()
    generate_static_html()
    print("Документация сгенерирована")
    