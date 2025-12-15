from django.contrib import admin
from .models import Kurs, Sertificat, Student, Worker, Study, Job, CompanyContact

@admin.register(Kurs)
class KursAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'title', 'date')
    list_filter = ('date',)

@admin.register(Sertificat)
class SertificatAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'desk', 'img')

admin.site.register(Student)
admin.site.register(Worker)
admin.site.register(Study)
admin.site.register(Job)
admin.site.register(CompanyContact)
