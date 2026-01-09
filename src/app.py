from flask import Flask
from flasgger import Swagger
from flask_cors import CORS
from infrastructure.databases import init_db
from api.routes import register_routes
import infrastructure.models 

def create_app():
    app = Flask(__name__)

    # Config CORS to allow Frontend connection
    CORS(app, resources={r"/*": {"origins": "*"}})

    swagger_config = {
        "headers": [],
        "specs": [
            {
                "endpoint": 'apispec',
                "route": '/apispec.json',
                "rule_filter": lambda rule: True,
                "model_filter": lambda tag: True,
            }
        ],
        "static_url_path": "/flasgger_static",
        "swagger_ui": True,
        "specs_route": "/docs/",
        "securityDefinitions": {
            "BearerAuth": {
                "type": "apiKey",
                "name": "Authorization",
                "in": "header",
                "description": "Format: Bearer <token>"
            }
        }
    }

    Swagger(app, config=swagger_config)
    
    register_routes(app)

    try:
        init_db(app)
        print("Database connected successfully!")
    except Exception as e:
        print(f"Database error: {e}")

    return app

if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=9999, debug=True)