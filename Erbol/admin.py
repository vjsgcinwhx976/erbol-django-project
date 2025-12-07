from .models import *
from django.contrib import admin
from .models import Worker



@admin.register(Kurs)
class RunAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'title', 'date')
    list_filter = ('date',)

@admin.register(Sertificat)
class ProtAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'desk', 'img')

admin.site.register(Student)
admin.site.register(Worker)

from django.contrib import admin
from .models import Study, Job, CompanyContact

admin.site.register(Study)
admin.site.register(Job)
admin.site.register(CompanyContact)