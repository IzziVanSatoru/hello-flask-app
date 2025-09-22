from flask import Flask

def create_app():
    # bikin instance Flask
    app = Flask(__name__)

    # import routes biar app kenal endpoint
    from .routes import main
    app.register_blueprint(main)

    return app
