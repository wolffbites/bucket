import os
from app import create_app

port = int(os.environ.get("PORT"))

app = create_app()

if __name__ == "__main__":
    app.run(debug=True, port=port)