from flask import Flask

from db import init_db
from routes.auth import bp as auth_bp
from routes.todos import bp as todos_bp

app = Flask(__name__)
app.secret_key = "dev-secret-key"
app.register_blueprint(auth_bp)
app.register_blueprint(todos_bp)

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
