from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models


class Student(models.Model):
    first_name = models.CharField('სახელი', max_length=100)
    last_name = models.CharField('გვარი', max_length=100)
    email = models.EmailField('ელფოსტა')
    age = models.PositiveIntegerField(
        'ასაკი', validators=[MinValueValidator(16), MaxValueValidator(60)]
    )
    course = models.CharField('კურსის დასახელება', max_length=150)

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
