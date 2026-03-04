from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    description  = models.TextField()
    create_at = models.DateTimeField(auto_now_add=True)

    def __dtr__(self):
        return self.name
