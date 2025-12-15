from django.contrib import admin
from django.urls import path, include
from Erbol.views import test_tg

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("Erbol.urls")),
    path("test-tg/", test_tg)

]


