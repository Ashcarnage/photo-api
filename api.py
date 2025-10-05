from flask import Flask, send_file
import random
import os

app = Flask(__name__)

PHOTOS_DIR = 'photos'
MESSAGE = "The coffee addict that's been in my mind lately"

@app.route('/')
def serve_photo():
    photos = [f for f in os.listdir(PHOTOS_DIR) if f.endswith('.jpg')]
    random_photo = random.choice(photos)
    photo_path = os.path.join(PHOTOS_DIR, random_photo)

    html = f'''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Coffee Addict</title>
        <style>
            body {{
                margin: 0;
                padding: 20px;
                display: flex;
                flex-direction: column;
                align-items: center;
                justify-content: center;
                min-height: 100vh;
                background-color: #f5f5f5;
                font-family: Arial, sans-serif;
            }}
            h1 {{
                color: #333;
                margin-bottom: 30px;
                text-align: center;
            }}
            img {{
                max-width: 90%;
                max-height: 70vh;
                border-radius: 10px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }}
        </style>
    </head>
    <body>
        <h1>{MESSAGE}</h1>
        <img src="/photo" alt="Random photo">
    </body>
    </html>
    '''
    return html

@app.route('/photo')
def get_photo():
    photos = [f for f in os.listdir(PHOTOS_DIR) if f.endswith('.jpg')]
    random_photo = random.choice(photos)
    photo_path = os.path.join(PHOTOS_DIR, random_photo)
    return send_file(photo_path, mimetype='image/jpeg')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
