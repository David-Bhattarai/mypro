
from flask import Blueprint, render_template, Response
from emotion_recognition import EmotionRecognizer

features_bp = Blueprint('features', __name__)

emotion_recognizer = EmotionRecognizer('chatbot_model.h5')

@features_bp.route('/profile')
def profile():
    return render_template('profile.html')

@features_bp.route('/chatbot')
def chatbot():
    return render_template('chatbot.html')

@features_bp.route('/emotion_detection')
def emotion_detection():
    return render_template('features/emotion.html')

def generate_frames():
    for frame in emotion_recognizer.get_frames():
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@features_bp.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')
v                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           