import os

from app import create_app

app = create_app()

if __name__ == '__main__':
    # Local only by default. Never turn on Flask debug here: its console runs code.
    app.run(host=os.getenv('HOST', '127.0.0.1'), port=5000)
