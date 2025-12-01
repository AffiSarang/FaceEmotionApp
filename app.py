from flask import Flask, render_template, request
from model import detect_emotion

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if 'file' not in request.files:
        return "No file uploaded", 400

    file = request.files['file']
    file_path = "static/uploads/upload.jpg"
    file.save(file_path)

    emotion = detect_emotion(file_path)
    return render_template('result.html', emotion=emotion)

if __name__ == "__main__":
    app.run(debug=True)
