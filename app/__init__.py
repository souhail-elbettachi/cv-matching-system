import os

from flask import Flask, jsonify

from app.database.models import db


def create_app(config=None):
    app = Flask(__name__, instance_relative_config=True)
    os.makedirs(app.instance_path, exist_ok=True)
    app.config.update(
        SQLALCHEMY_DATABASE_URI="sqlite:///" + os.path.join(app.instance_path, "analyses.db"),
        MAX_CONTENT_LENGTH=5 * 1024 * 1024,
    )
    app.config.update(config or {})

    db.init_app(app)

    from app.routes import bp

    app.register_blueprint(bp)

    @app.errorhandler(413)
    def fichier_trop_grand(_):
        return jsonify({"error": "Fichier trop volumineux (5 Mo maximum)."}), 413

    with app.app_context():
        db.create_all()

    return app
