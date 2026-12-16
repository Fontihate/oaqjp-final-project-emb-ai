<div align="center">

# 🎭 Detector de emociones

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![Flask](https://img.shields.io/badge/Flask-000000?style=for-the-badge&logo=flask&logoColor=white) ![IBM Watson NLP](https://img.shields.io/badge/IBM_Watson_NLP-052FAD?style=for-the-badge&logo=ibm&logoColor=white)

</div>

Aplicación web que analiza un texto en inglés y dice qué emoción domina: alegría, tristeza, miedo, asco o enfado.

> **English:** Flask web app that detects the dominant emotion in a text with IBM Watson NLP.

> [!NOTE]
> Proyecto final de [Developing AI Applications with Python and Flask](https://www.coursera.org/account/accomplishments/verify/NAB9ZETWLED7), de IBM. La interfaz (`templates/` y `static/`) viene de la plantilla del curso; la lógica de `EmotionDetection/`, el servidor y las pruebas son el ejercicio.

## 🧭 Cómo funciona

```mermaid
flowchart LR
    N([Navegador]) -->|texto| F[Flask: /emotionDetector] --> E[EmotionDetection] --> W[Watson NLP]
    W --> E -->|puntuaciones y emoción dominante| F --> N
```

## 🚀 Usar

```bash
pip install flask requests
python server.py
```

Y abre <http://localhost:5000>. Las pruebas van con `python -m unittest test_emotion_detection`.

El servicio de Watson es el del laboratorio del curso: puede que fuera de él no responda.

## 📄 Licencia

[Apache 2.0](LICENSE), la de la plantilla original.
