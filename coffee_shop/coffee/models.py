from django.db import models

# Create your models here.

class CoffeeItem(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=50)
    flavor = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=5, decimal_places=2)
    is_available = models.BooleanField(default=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f'{self.name} ({self.flavor})'