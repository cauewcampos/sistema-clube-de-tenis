from django.db import models

class Equipment(models.Model):
    name = models.CharField(max_length=255)
    register_number = models.IntegerField(null=True)
    register_date = models.DateField(null=True)

    def __str__(self):
        return f"{self.name}"
