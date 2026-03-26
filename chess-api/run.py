import os

from dotenv import load_dotenv

from app import create_app, socketio

load_dotenv()

config_name = os.getenv("FLASK_ENV", "development")
app = create_app(config_name)


if __name__ == "__main__":
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", "5000"))
    socketio.run(app, host=host, port=port)
