from rest_framework import viewsets
from rest_framework.viewsets import ReadOnlyModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response

from .models import Kurs, Sertificat, Student, Worker, Study, Job
from .serializers import (
    KursSerializer,
    SertificatSerializer,
    StudentSerializer,
    WorkerSerializer,
)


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


class StudyAPIView(APIView):
    def __post__(self, request):
        Study.objects.create(
            full_name=request.data.get("full_name"),
            phone=request.data.get("phone"),
            email=request.data.get("email")
        )
        return Response({"message": "Заявка на обучение получена"})


class JobAPIView(APIView):
    def __post__(self, request):
        Job.objects.create(
            full_name=request.data.get("full_name"),
            phone=request.data.get("phone"),
            email=request.data.get("email"),
            desired_position=request.data.get("desired_position"),
            desired_salary=request.data.get("desired_salary")
        )
        return Response({"message": "Заявка на работу получена"})


class ContactsAPIView(APIView):
    def __get__(self, request):
        return Response({
            "email": "company@example.com",
            "social": "@company_official",
            "phone": "+7 (900) 123-45-67",
            "address": "г. Москва, ул. Примерная, 1",
            "logo_url": "https://example.com/logo.png"
        })
