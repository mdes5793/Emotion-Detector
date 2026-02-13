"""
This module provides emotion analysis functionality.
It processes text input and returns emotion scores
along with the dominant emotion.
"""
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("Emotion Detector")

@app.route("/emotionDetector")
def sent_analyzer():
    """
    Analyze the given text and return the dominant emotion.

    Args:
        text (str): Input sentence to analyze.

    Returns:
        str: Scores and Dominant emotion detected.
    """
    text_to_analyze = request.args.get('textToAnalyze')

    response = emotion_detector(text_to_analyze)
    print(response)
    dominant_emotion = response['dominant_emotion']
    if dominant_emotion is None:
        return "Invalid input! Try again."

    return (
        f"For the given statement, the system response is "
        f"'anger': {response['anger']}, "
        f"'disgust': {response['disgust']}, "
        f"'fear': {response['fear']}, "
        f"'joy': {response['joy']} and "
        f"'sadness': {response['sadness']}. "
        f"The dominant emotion is <b>{dominant_emotion}</b>.")

@app.route("/")
def render_index_page():
    """
    Render the landing page

    Args:
        None

    Returns:
        Landing page
    """
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
