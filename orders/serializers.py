from rest_framework import serializers

from .models import (
    Order,
    OrderItem,
)


class OrderItemSerializer(serializers.ModelSerializer):

    total_price = serializers.SerializerMethodField()

    class Meta:

        model = OrderItem

        fields = (

            "id",
            "product_name",
            "variant_weight",
            "quantity",
            "unit_price",
            "total_price",

        )

        read_only_fields = fields

    def get_total_price(self, obj):

        return obj.total_price


class OrderSerializer(serializers.ModelSerializer):

    items = OrderItemSerializer(
        many=True,
        read_only=True,
    )

    total_items = serializers.SerializerMethodField()

    class Meta:

        model = Order

        fields = (

            "id",
            "order_id",
            "status",
            "payment_method",
            "payment_status",
            "shipping_address",
            "subtotal",
            "delivery_charge",
            "discount_amount",
            "total_price",
            "total_items",
            "notes",
            "items",
            "created_at",

        )

        read_only_fields = (

            "id",
            "order_id",
            "payment_status",
            "subtotal",
            "discount_amount",
            "total_price",
            "created_at",

        )

    def get_total_items(self, obj):

        return obj.items.count()


class PlaceOrderSerializer(serializers.Serializer):

    shipping_address = serializers.CharField(
        max_length=500,
        trim_whitespace=True,
    )

    payment_method = serializers.ChoiceField(
        choices=Order.PaymentMethod.choices,
    )

    notes = serializers.CharField(
        required=False,
        allow_blank=True,
        max_length=1000,
    )

    def validate_shipping_address(self, value):

        if len(value.strip()) < 10:

            raise serializers.ValidationError(
                "Shipping address is too short."
            )

        return value

    def validate(self, attrs):

        request = self.context.get("request")

        if not request.user.cart.items.exists():

            raise serializers.ValidationError(
                {
                    "cart": (
                        "Your cart is empty."
                    )
                }
            )

        return attrs