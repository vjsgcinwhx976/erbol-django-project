from django.db import models


class Kurs(models.Model):
    name = models.CharField(max_length=100)
    title = models.CharField(max_length=40)
    date = models.DateField(null=True, blank=True)

class Sertificat(models.Model):
    title = models.CharField(max_length=30)
    desk = models.CharField(max_length=10)
    img = models.ImageField(upload_to='img/')

class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=45)
    age = models.PositiveIntegerField()
    cource = models.CharField(max_length=50)
    start_study = models.DateField()
    end_study = models.DateField(null=True, blank=True)
    category = models.ForeignKey(Kurs, on_delete=models.CASCADE, null=True,blank=True)

class Worker(models.Model):
        name = models.CharField(max_length=100)
        category = models.CharField(max_length=50)

        start_date = models.DateField(null=True, blank=True)
        workplace = models.CharField(max_length=120, null=True, blank=True)
        end_date = models.DateField(null=True, blank=True)
        salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)


class Study(models.Model):
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=25)
    email = models.EmailField()

    def str(self):
        return f"{self.full_name}"



class Job(models.Model):
    full_name = models.CharField(max_length=150)
    phone = models.CharField(max_length=25)
    email = models.EmailField()
    desired_position = models.CharField(max_length=100)
    desired_salary = models.CharField(max_length=50)

    def str(self):
        return f"{self.full_name}"



class CompanyContact(models.Model):
    email = models.EmailField()
    social = models.CharField(max_length=100, help_text="Ссылка на соцсеть или никнейм")
    phone = models.CharField(max_length=25)
    address = models.CharField(max_length=255)
    logo_url = models.URLField(help_text="Ссылка на логотип компании")

    def str(self):
        return f"Контакты компании: {self.email}"