from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import (
    CompanyContact,
    Job,
    Kurs,
    Sertificat,
    Student,
    Study,
    Worker,
)

from .bot import send_message

WATCH_MODELS = [CompanyContact, Job, Kurs, Sertificat, Student, Study, Worker]


@receiver(post_save)
def notify_all_models(sender, instance, created, **kwargs):
    if not created:
        return

    if sender not in WATCH_MODELS:
        return

    text = f"Новая запись в модели {sender.__name__}:\n\n{instance}"
    send_message(text)

def notify_new_study(sender, instance, created, **kwargs):
    if created:
        text = (
            "📝 Новая заявка на обучение!\n"
            f"Имя: {instance.full_name}\n"
            f"Телефон: {instance.phone}\n"
            f"Email: {instance.email}"
        )
        send_message(text)



