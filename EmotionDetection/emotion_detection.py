import requests
import json

def emotion_detector(text_to_analyze):
    # URL proporcionada por las instrucciones
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'
    
    # Headers requeridos
    headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}
    
    # Formato JSON de entrada con la variable text_to_analyze
    input_json = { "raw_document": { "text": text_to_analyze } }
    
    # Hacemos la petición POST a la API
    response = requests.post(url, headers=headers, json=input_json)
    
    # Convertimos el texto de la respuesta en un diccionario de Python
    response_dict = json.loads(response.text)
    
    # Si la API devuelve un error (por ejemplo, si el texto está vacío), evitamos que el código se rompa
    if 'emotionPredictions' not in response_dict:
        return None
    
    # Extraemos el diccionario de emociones de la respuesta
    emotions = response_dict['emotionPredictions'][0]['emotion']
    
    # Obtenemos los puntajes de cada emoción
    anger_score = emotions['anger']
    disgust_score = emotions['disgust']
    fear_score = emotions['fear']
    joy_score = emotions['joy']
    sadness_score = emotions['sadness']
    
    # Creamos un diccionario con los puntajes
    formatted_emotions = {
        'anger': anger_score,
        'disgust': disgust_score,
        'fear': fear_score,
        'joy': joy_score,
        'sadness': sadness_score
    }
    
    # Encontramos la emoción con el puntaje más alto usando la función max()
    # max() usa el diccionario formatted_emotions y usa .get para comparar los valores numéricos
    dominant_emotion = max(formatted_emotions, key=formatted_emotions.get)
    
    # Añadimos la emoción dominante a nuestro diccionario final
    formatted_emotions['dominant_emotion'] = dominant_emotion
    
    # Devolvemos el diccionario con el formato exacto que piden las instrucciones
    return formatted_emotions