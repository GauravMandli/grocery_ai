from django.db import models
from accounts.models import User
from django.utils.text import slugify

# Create your models here.

def product_image_path(instance, filename):

    return f"products/{instance.category.name}/{filename}"

class Category(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True
    )

    class Meta:
        verbose_name_plural = "Categories"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Product(models.Model):

    class ProductType(models.TextChoices):
        FIXED = "fixed", "Fixed"
        DYNAMIC = "dynamic", "Dynamic"

    vendor = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="products"
    )

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name="products"
    )

    name = models.CharField(
        max_length=200
    )

    slug = models.SlugField(
        unique=True,
        blank=True
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to=product_image_path
    )

    product_type = models.CharField(
        max_length=20,
        choices=ProductType.choices,
        default=ProductType.FIXED
    )

    price_per_kg = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    is_available = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.name


class ProductVariant(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE,
        related_name="variants"
    )

    weight = models.CharField(
        max_length=20
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    stock = models.PositiveIntegerField(
        default=0
    )
    
    expiry_date = models.DateField(
        null=True,
        blank=True
    )

    class Meta:
        ordering = ["price"]

    def __str__(self):
        return f"{self.product.name} - {self.weight}"

def save(self, *args, **kwargs):

    if not self.slug:
        self.slug = slugify(self.name)

    super().save(*args, **kwargs)