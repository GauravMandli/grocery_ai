from django.db import models

from decimal import Decimal
from uuid import uuid4

from django.core.validators import MinValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

from accounts.models import User
from products.models import ProductVariant


# Create your models here.

class Order(models.Model):

    class Status(models.TextChoices):

        PENDING = "pending", _("Pending")
        ACCEPTED = "accepted", _("Accepted")
        PROCESSING = "processing", _("Processing")
        SHIPPED = "shipped", _("Shipped")
        OUT_FOR_DELIVERY = "out_for_delivery", _("Out For Delivery")
        DELIVERED = "delivered", _("Delivered")
        CANCELLED = "cancelled", _("Cancelled")
        REFUNDED = "refunded", _("Refunded")

    class PaymentMethod(models.TextChoices):

        COD = "cod", _("Cash On Delivery")
        UPI = "upi", _("UPI")
        CARD = "card", _("Card")
        NET_BANKING = "net_banking", _("Net Banking")

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="orders",
    )

    order_id = models.UUIDField(
        default=uuid4,
        editable=False,
        unique=True,
    )

    status = models.CharField(
        max_length=30,
        choices=Status.choices,
        default=Status.PENDING,
        db_index=True,
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PaymentMethod.choices,
        default=PaymentMethod.COD,
    )

    payment_status = models.BooleanField(
        default=False,
    )

    shipping_address = models.TextField()

    subtotal = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )

    delivery_charge = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )

    discount_amount = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )

    total_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )

    notes = models.TextField(
        blank=True,
        null=True,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    updated_at = models.DateTimeField(
        auto_now=True,
    )

    class Meta:

        db_table = "orders"

        ordering = ["-created_at"]

        indexes = [

            models.Index(fields=["status"]),
            models.Index(fields=["created_at"]),
            models.Index(fields=["payment_status"]),

        ]

    def __str__(self):

        return f"Order {self.order_id}"

    @property
    def total_items(self):

        return self.items.count()

    def calculate_totals(self):

        subtotal = sum(
            item.total_price
            for item in self.items.all()
        )

        self.subtotal = subtotal

        self.total_price = (
            subtotal
            + self.delivery_charge
            - self.discount_amount
        )

        self.save(
            update_fields=[
                "subtotal",
                "total_price",
            ]
        )


class OrderItem(models.Model):

    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items",
    )

    variant = models.ForeignKey(
        ProductVariant,
        on_delete=models.PROTECT,
        related_name="order_items",
    )

    product_name = models.CharField(
        max_length=255,
    )

    variant_weight = models.CharField(
        max_length=50,
    )

    quantity = models.PositiveIntegerField(
        validators=[
            MinValueValidator(1)
        ]
    )

    unit_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    class Meta:

        db_table = "order_items"

        ordering = ["-created_at"]

        indexes = [

            models.Index(fields=["created_at"]),

        ]

    def __str__(self):

        return (
            f"{self.product_name} "
            f"({self.variant_weight}) "
            f"x {self.quantity}"
        )

    @property
    def total_price(self):

        return (
            self.unit_price
            * self.quantity
        )

    def save(self, *args, **kwargs):

        if not self.product_name:
            self.product_name = (
                self.variant.product.name
            )

        if not self.variant_weight:
            self.variant_weight = (
                str(self.variant.weight)
            )

        if not self.unit_price:
            self.unit_price = (
                self.variant.price
            )

        super().save(*args, **kwargs)