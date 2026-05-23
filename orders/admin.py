from django.contrib import admin

from .models import (
    Order,
    OrderItem,
)

# Register your models here.

class OrderItemInline(admin.TabularInline):

    model = OrderItem

    extra = 0

    readonly_fields = (
        "product_name",
        "variant_weight",
        "unit_price",
        "total_price",
        "created_at",
    )

    fields = (
        "product_name",
        "variant_weight",
        "quantity",
        "unit_price",
        "total_price",
        "created_at",
    )

    can_delete = False

    show_change_link = True


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "order_id",
        "user",
        "status",
        "payment_method",
        "payment_status",
        "total_price",
        "total_items",
        "created_at",
    )

    list_filter = (
        "status",
        "payment_status",
        "payment_method",
        "created_at",
    )

    search_fields = (
        "order_id",
        "user__username",
        "user__email",
    )

    readonly_fields = (
        "order_id",
        "subtotal",
        "total_price",
        "created_at",
        "updated_at",
    )

    ordering = (
        "-created_at",
    )

    list_per_page = 25

    date_hierarchy = "created_at"

    inlines = [
        OrderItemInline
    ]

    fieldsets = (

        (
            "Order Information",
            {
                "fields": (
                    "order_id",
                    "user",
                    "status",
                )
            },
        ),

        (
            "Payment Information",
            {
                "fields": (
                    "payment_method",
                    "payment_status",
                    "subtotal",
                    "delivery_charge",
                    "discount_amount",
                    "total_price",
                )
            },
        ),

        (
            "Shipping Information",
            {
                "fields": (
                    "shipping_address",
                    "notes",
                )
            },
        ),

        (
            "Timestamps",
            {
                "fields": (
                    "created_at",
                    "updated_at",
                )
            },
        ),

    )

    def total_items(self, obj):

        return obj.items.count()

    total_items.short_description = "Total Items"


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "order",
        "product_name",
        "variant_weight",
        "quantity",
        "unit_price",
        "total_price",
        "created_at",
    )

    list_filter = (
        "created_at",
    )

    search_fields = (
        "product_name",
        "order__order_id",
    )

    readonly_fields = (
        "product_name",
        "variant_weight",
        "unit_price",
        "total_price",
        "created_at",
    )

    ordering = (
        "-created_at",
    )

    list_per_page = 25

    def total_price(self, obj):

        return (
            obj.unit_price
            * obj.quantity
        )

    total_price.short_description = "Total Price"