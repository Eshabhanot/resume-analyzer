from flask import Flask
from app.routes.main import main_bp


def create_app() -> Flask:
    app = Flask(__name__, template_folder='app/templates', static_folder='app/static')
    app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5 MB
    app.config['UPLOAD_FOLDER'] = 'temp'
    app.register_blueprint(main_bp)
    return app


if __name__ == '__main__':
    app = create_app()
    app.run(host='0.0.0.0', port=5000, debug=True)
