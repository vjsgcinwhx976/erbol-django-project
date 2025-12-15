from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    KursViewSet,
    SertificatViewSet,
    StudentViewSet,
    WorkerViewSet,
    StudyAPIView,
    JobAPIView,
    ContactsAPIView,
    TelegramAPIView
)

router = DefaultRouter()
router.register(r'kurs', KursViewSet)
router.register(r'sertificat', SertificatViewSet)
router.register(r'student', StudentViewSet)
router.register(r'worker', WorkerViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('study/', StudyAPIView.as_view(), name='study'),
    path('job/', JobAPIView.as_view(), name='job'),
    path('contacts/', ContactsAPIView.as_view(), name='contacts'),
    path('telegram/', TelegramAPIView.as_view(), name='telegram'),
    path('test-tg/', TelegramAPIView.as_view(), name='test-tg'),
]











