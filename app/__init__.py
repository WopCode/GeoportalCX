import secrets

from flask import Flask, abort, request, session

from .config import Config


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.config['UPLOAD_FOLDER'] = str(Config.UPLOAD_FOLDER)
    Config.UPLOAD_FOLDER.mkdir(parents=True, exist_ok=True)

    from .routes import bp
    app.register_blueprint(bp)

    @app.before_request
    def verificar_csrf():
        if request.method == 'POST':
            token = session.get('csrf')
            if not token or not secrets.compare_digest(token, request.form.get('csrf', '')):
                abort(400, 'Token CSRF invalido')

    @app.context_processor
    def inyectar_csrf():
        if 'csrf' not in session:
            session['csrf'] = secrets.token_hex(16)
        return {'csrf_token': session['csrf'], 'es_admin': session.get('admin', False)}

    return app
