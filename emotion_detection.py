import requests

def emotion_detector(text_to_analyse):
    """
    This function sends text to Watson NLP Emotion Detection API
    and returns the detected emotions.
    """

    # Nếu input rỗng → trả lỗi (Task 7 dùng luôn)
    if text_to_analyse.strip() == "":
        return {
            "status": 400,
            "message": "Invalid input! Please enter some text."
        }

    url = "https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict"

    headers = {
        "grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"
    }

    input_json = {
        "raw_document": {
            "text": text_to_analyse
        }
    }

    response = requests.post(url, json=input_json, headers=headers)

    # Nếu API lỗi
    if response.status_code != 200:
        return {
            "status": response.status_code,
            "message": "Error in API call"
        }

    formatted_response = response.json()

    emotions = formatted_response['emotionPredictions'][0]['emotion']

    return {
        "anger": emotions['anger'],
        "disgust": emotions['disgust'],
        "fear": emotions['fear'],
        "joy": emotions['joy'],
        "sadness": emotions['sadness']
    }