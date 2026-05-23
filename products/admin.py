from django.contrib import admin
from .models import (
    Category,
    Product,
    ProductVariant,
)
# Register your models here.

class ProductVariantInline(admin.TabularInline):

    model = ProductVariant
    extra = 1
    min_num = 1


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
    )

    search_fields = (
        "name",
    )

    ordering = (
        "name",
    )


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "name",
        "vendor",
        "category",
        "product_type",
        "is_available",
        "created_at",
    )

    list_filter = (
        "product_type",
        "is_available",
        "category",
    )

    search_fields = (
        "name",
        "description",
    )

    prepopulated_fields = {
        "slug": ("name",)
    }

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    ordering = (
        "-created_at",
    )

    autocomplete_fields = (
        "vendor",
        "category",
    )

    inlines = [
        ProductVariantInline
    ]


@admin.register(ProductVariant)
class ProductVariantAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "product",
        "weight",
        "price",
        "stock",
        "expiry_date",
    )

    list_filter = (
        "product",
    )

    search_fields = (
        "product__name",
        "weight",
    )

    ordering = (
        "price",
    )