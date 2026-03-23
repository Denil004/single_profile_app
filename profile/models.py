from django.core.exceptions import ValidationError
from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()

    def clean(self):
        if not self.name or not self.name.strip():
            raise ValidationError({"name": "Name should not be empty."})
        if self.age is None or self.age <= 0:
            raise ValidationError({"age": "Age should be a positive number."})

    def save(self, *args, **kwargs):
        self.pk = 1
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
