
from django.contrib import admin

from .models import Cart, CartItem
# Register your models here.

class CartItemInline(admin.TabularInline):

    model = CartItem

    extra = 0

    autocomplete_fields = [
        "variant"
    ]

    readonly_fields = [
        "created_at",
    ]


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "user",
        "total_items",
        "created_at",
    )

    search_fields = (
        "user__username",
        "user__email",
    )

    list_filter = (
        "created_at",
    )

    readonly_fields = (
        "created_at",
    )

    autocomplete_fields = (
        "user",
    )

    inlines = [
        CartItemInline
    ]

    def total_items(self, obj):

        return obj.items.count()

    total_items.short_description = (
        "Total Items"
    )


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "cart",
        "variant",
        "quantity",
        "created_at",
    )

    search_fields = (
        "variant__product__name",
    )

    list_filter = (
        "created_at",
    )

    readonly_fields = (
        "created_at",
    )

    autocomplete_fields = (
        "cart",
        "variant",
    )

    list_select_related = (
        "cart",
        "variant",
    )