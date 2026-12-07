from django.core.validators import MinValueValidator
from django.db import models

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name = 'Название')
    slug = models.SlugField(max_length=200, unique=True, verbose_name = 'URL')
    description = models.TextField(max_length=500, verbose_name = 'Описание',blank=True)
    price = models.DecimalField (max_digits=10, decimal_places=2, validators = [MinValueValidator(0)], verbose_name = 'Цена')
    stock = models.IntegerField( validators=[MinValueValidator(0)], verbose_name = 'Количество в наличии' )
    is_active = models.BooleanField(default=True, verbose_name = 'Активно')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name = 'Создано')
    updated_at = models.DateTimeField(auto_now=True, verbose_name= 'Обновлено')
    category = models.ForeignKey ('Category', on_delete=models.PROTECT, null=True,blank=True, verbose_name='Категория')
    image = models.ImageField (upload_to='products/',blank=True,verbose_name="Изображение")
    def __str__(self):
        return self.name
    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"


class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name = 'Название')
    slug = models.SlugField(max_length=200, unique=True, verbose_name='URL')

    # Текстовое представление категории
    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
