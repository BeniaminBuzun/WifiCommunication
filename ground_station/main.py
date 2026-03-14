import os
import threading

from flask import Flask, render_template_string, send_from_directory

from ground_station.CommsServer import CommsServer

app = Flask(__name__)
ip = "localhost"
port = 5555
IMAGE_FOLDER = 'data'

messages = []


# display single image
@app.route('/images/<filename>')
def serve_image(filename):
    return send_from_directory(IMAGE_FOLDER, filename)

# display messages
@app.route('/messages')
def display_messages():
    html_template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Image Gallery</title>
        <style>
            body { background: #1a1a1a; color: white; font-family: sans-serif; text-align: center; }
            img { max-width: 250px; border-radius: 4px; display: block; }
            p { margin-top: 10px; font-size: 12px; color: #bbb; }
        </style>
    </head>
    <body>
        <h1>Received Messages</h1>
            {% for message in messages %}
                <h3>{{ message }}</h3>
            {% endfor %}
    </body>
    </html>
    """
    return render_template_string(html_template, messages=messages)

# display images
@app.route('/')
def index():
    images = [f for f in os.listdir(IMAGE_FOLDER)
              if f.lower().endswith(('.png', '.jpg', '.jpeg', '.gif'))]

    html_template = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Image Gallery</title>
        <style>
            body { background: #1a1a1a; color: white; font-family: sans-serif; text-align: center; }
            .grid { display: flex; flex-wrap: wrap; justify-content: center; gap: 15px; padding: 20px; }
            .card { background: #333; padding: 10px; border-radius: 8px; }
            img { max-width: 250px; border-radius: 4px; display: block; }
            p { margin-top: 10px; font-size: 12px; color: #bbb; }
        </style>
    </head>
    <body>
        <h1>Received Images</h1>
        <div class="grid">
            {% for img in images %}
            <div class="card">
                <img src="/images/{{ img }}">
                <a href ="/images/{{ img }}">asdsdgwasxdsd</a>
            </div>
            {% endfor %}
        </div>
        <button onclick="location.reload()">Refresh Gallery</button>
    </body>
    </html>
    """
    return render_template_string(html_template, images=images)
def connection():
    comms = CommsServer(ip,port)

    while True:
        comms.recive(messages)


if __name__ == "__main__":
    # receiving thread
    thread = threading.Thread(target=connection, daemon=True)
    thread.start()

    app.run(host='0.0.0.0', port=5000)