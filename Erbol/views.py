from rest_framework.viewsets import ReadOnlyModelViewSet
from .models import Kurs, Sertificat, Student, Worker, Study, Job, CompanyContact
from .serializers import KursSerializer, SertificatSerializer, StudentSerializer, WorkerSerializer
from .bot import send_message
from rest_framework.views import APIView
from rest_framework.response import Response


import requests
import os
from django.http import HttpResponse

def test_tg(request):
    token = os.getenv("TELEGRAM_TOKEN")
    chat_id = os.getenv("TELEGRAM_CHAT_ID")

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = {
        "chat_id": chat_id,
        "text": "Тестовое сообщение: бот жив!"
    }

    r = requests.post(url, data=data)
    return HttpResponse(r.text)


class TelegramAPIView(APIView):
    def get(self, request):
        send_message("GET запрос с сайта!")
        return Response({"message": "Сообщение отправлено через GET"})

    def post(self, request):
        data = request.data.get("text", "Пустое сообщение")
        send_message(f"POST запрос с сайта: {data}")
        return Response({"message": "Сообщение отправлено через POST"})

# ViewSets для моделей
class KursViewSet(ReadOnlyModelViewSet):
    queryset = Kurs.objects.all()
    serializer_class = KursSerializer

class SertificatViewSet(ReadOnlyModelViewSet):
    queryset = Sertificat.objects.all()
    serializer_class = SertificatSerializer

class StudentViewSet(ReadOnlyModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer

class WorkerViewSet(ReadOnlyModelViewSet):
    queryset = Worker.objects.all()
    serializer_class = WorkerSerializer

# APIView для форм
class StudyAPIView(APIView):
    def post(self, request):
        Study.objects.create(
            full_name=request.data.get("full_name"),
            phone=request.data.get("phone"),
            email=request.data.get("email")
        )
        return Response({"message": "Заявка на обучение получена"})

class JobAPIView(APIView):
    def post(self, request):
        Job.objects.create(
            full_name=request.data.get("full_name"),
            phone=request.data.get("phone"),
            email=request.data.get("email"),
            desired_position=request.data.get("desired_position"),
            desired_salary=request.data.get("desired_salary")
        )
        return Response({"message": "Заявка на работу получена"})

class ContactsAPIView(APIView):
    def get(self, request):
        return Response({
            "email": "company@example.com",
            "social": "@company_official",
            "phone": "+7 (900) 123-45-67",
            "address": "г. Москва, ул. Примерная, 1",
            "logo_url": "https://example.com/logo.png"
        })

# Telegram API
class TelegramAPIView(APIView):
    def get(self, request):
        send_message("GET запрос с сайта!")
        return Response({"message": "Сообщение отправлено через GET"})

    def post(self, request):
        data = request.data.get("text", "Пустое сообщение")
        send_message(f"POST запрос с сайта: {data}")
        return Response({"message": "Сообщение отправлено через POST"})
