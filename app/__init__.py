from flask import Flask

def create_app(config: dict | None = None):
    app = Flask(__name__, template_folder="../templates")
    if config:
        app.config.update(config)

    # import and register blueprints
    from .views.cv import cv_bp
    app.register_blueprint(cv_bp)

    return app
