from django.db import models
from django.urls import reverse

class Computer(models.Model):
    BRAND_CHOICES = [
        ('dell', 'Dell'),
        ('hp', 'HP'),
        ('lenovo', 'Lenovo'),
        ('asus', 'Asus'),
        ('acer', 'Acer'),
        ('apple', 'Apple'),
        ('msi', 'MSI'),
        ('samsung', 'Samsung'),
        ('boshqa', 'Boshqa'),
    ]

    name = models.CharField(max_length=200, verbose_name="Kompyuter nomi")
    brand = models.CharField(max_length=20, choices=BRAND_CHOICES, verbose_name="Brend")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narx ($)")
    processor = models.CharField(max_length=100, verbose_name="Protsessor")
    ram = models.PositiveIntegerField(verbose_name="RAM (GB)")
    storage = models.PositiveIntegerField(verbose_name="Xotira (GB)")
    gpu = models.CharField(max_length=100, blank=True, verbose_name="Grafik karta")
    description = models.TextField(blank=True, verbose_name="Tavsif")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Qo'shilgan vaqti")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Yangilangan vaqti")

    class Meta:
        verbose_name = "Kompyuter"
        verbose_name_plural = "Kompyuterlar"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.get_brand_display()}"

    def get_absolute_url(self):
        return reverse('computer_detail', kwargs={'pk': self.pk})
