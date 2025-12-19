from flask import Flask
from flask_cors import CORS

# Import routes blueprint
from routes import routes

app = Flask(__name__)

# Enable CORS (important for frontend connection)
CORS(app)

# Register routes
app.register_blueprint(routes, url_prefix="/api")

# Run the server
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
