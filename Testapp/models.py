
from django.db import models

# Create your models here.

class Person(models.Model):
    نام = models.CharField(max_length=100)
    نام_خانوادگی = models.CharField(max_length=100)
    سن = models.IntegerField()
    def __str__(self):
        return f'{self.first_name} {self.last_name}'
    class Meta:
        db_table = 'Person'
        verbose_name = 'شخص'
        verbose_name_plural = "اشخاص"

class Education(models.Model):
    DEGREE_CHOICES = [
        ('Diploma','دیپلم'),
        ( 'Bachelor','کارشناسی'),
        ('master','کارشناسی ارشد'),
        ( 'professional','دکتری',),
    ]
    مدرک = models.CharField(
        max_length=100,
        choices=DEGREE_CHOICES,

    )
    def __str__(self):
        return f'{self.مدرک}'
    class Meta:
        db_table = 'education'
        verbose_name='تحصیلات'
        verbose_name_plural = "تحصیلات"