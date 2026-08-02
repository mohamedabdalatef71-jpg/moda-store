from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="اسم المنتج")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="السعر")
    description = models.TextField(blank=True, null=True, verbose_name="وصف المنتج")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="صورة المنتج")

    def __str__(self):
        return self.name