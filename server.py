"""
This module defines a Flask web application for Emotion Detection.
It provides routes to analyze text for emotions and render the index page.
"""
from flask import Flask, render_template, request
from EmotionDetection.emotion_detection import emotion_detector

app = Flask("EmotionDetector")

@app.route("/emotionDetector")
def sent_analyzer():
    """
    Analyze the text provided in the 'textToAnalyze' query parameter
    for emotions using the emotion_detector function.
    
    Returns:
        str: A formatted string with emotion scores and the dominant emotion,
             or an error message if the input is invalid.
    """
    text_to_analyze = request.args.get('textToAnalyze')
    response = emotion_detector(text_to_analyze)

    if response['dominant_emotion'] is None:
        return "Invalid text! Please try again."

    anger = response['anger']
    disgust = response['disgust']
    fear = response['fear']
    joy = response['joy']
    sadness = response['sadness']
    dominant_emotion = response['dominant_emotion']

    return (f"For the given statement, the system response is 'anger': {anger}, "
            f"'disgust': {disgust}, 'fear': {fear}, 'joy': {joy} "
            f"and 'sadness': {sadness}. The dominant emotion is {dominant_emotion}.")

@app.route("/")
def render_index_page():
    """
    Render the index.html page for the user interface.
    
    Returns:
        str: The rendered HTML template.
    """
    return render_template('index.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
    