from rest_framework.views import APIView
from rest_framework.response import Response
import requests
import os

class TelegramAPIView(APIView):
    def get(self, request):
        token = os.getenv("TELEGRAM_TOKEN") or "ТОКЕН_БОТА"
        chat_id = os.getenv("TELEGRAM_CHAT_ID") or "7942885548"
        text = "Тестовое сообщение из Django GET!"

        url = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = {"chat_id": chat_id, "text": text}

        response = requests.get(url, params=payload)
        print(response.status_code, response.text)

        if response.status_code == 200:
            return Response({"message": "Сообщение отправлено через GET"})
        else:
            return Response({"error": response.text}, status=400)

    def post(self, request):
        token = os.getenv("TELEGRAM_TOKEN") or "ТОКЕН_БОТА"
        chat_id = os.getenv("TELEGRAM_CHAT_ID") or "7942885548"

        text = request.data.get("text", "Сообщение из POST")

        url = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = {"chat_id": chat_id, "text": text}

        response = requests.get(url, params=payload)
        print(response.status_code, response.text)

        if response.status_code == 200:
            return Response({"message": "Сообщение отправлено через POST"})
        else:
            return Response({"error": response.text}, status=400)
