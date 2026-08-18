from django.db import models

class Product(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название товара")
    article = models.CharField(max_length=100, unique=True, verbose_name="Артикул")
    brand = models.CharField(max_length=100, verbose_name="Бренд")
    material = models.CharField(max_length=150, verbose_name="Материал")
    size = models.CharField(max_length=50, verbose_name="Размер")
    seats_count = models.IntegerField(verbose_name="Количество мест")
    rating = models.FloatField(verbose_name="Рейтинг")
    image = models.ImageField(upload_to='products_images/', verbose_name="Фото")
    is_available = models.BooleanField(default=True, verbose_name="В наличии")

    def __str__(self):
        return f"{self.title} ({self.article})"