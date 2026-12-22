import os
import cv2
from flask import Flask, render_template, request, url_for, jsonify
from flask_cors import CORS
from werkzeug.utils import secure_filename
from model import model
from database import SessionLocal, Log

app = Flask(__name__, template_folder='static/html', static_folder='static')
CORS(app)

UPLOAD_FOLDER = os.path.join('static', 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route('/', methods=['GET', 'POST'])
def index():
    image_url = None

    if request.method == 'POST':
        file = request.files.get('file')
        if file and file.filename != '':
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)

            img_with_boxes, result_list= model.model_img_box(filepath)
            cv2.imwrite(filepath, img_with_boxes)

            image_url = url_for('static', filename=f'uploads/{filename}')

    return render_template('index.html', image_url=image_url)

@app.route('/logs', methods=['GET'])
def get_logs():
    db = SessionLocal()
    try:
        logs = db.query(Log).all()
        result = [
            {"id": log.id, "id_person": log.id_person, "type": log.type}
            for log in logs
        ]
        return jsonify(result)
    finally:
        db.close()


@app.route('/logs_page', methods=['GET'])
def logs_page():
    return render_template('logs.html')

if __name__ == '__main__':
    app.run(debug=True)
