from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

if __name__ == '__main__':
    # Render provides a 'PORT' environment variable; we must use it
    port = int(os.environ.get("PORT", 8080))
    # host='0.0.0.0' allows external access to the server
    app.run(host='0.0.0.0', port=port)