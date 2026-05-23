from rest_framework import serializers

from .models import Cart, CartItem
from products.serializers import ProductVariantSerializer
from products.models import ProductVariant


class CartItemSerializer(serializers.ModelSerializer):

    variant = ProductVariantSerializer(
        read_only=True
    )

    total_price = serializers.SerializerMethodField()

    class Meta:

        model = CartItem

        fields = (
            "id",
            "variant",
            "quantity",
            "total_price",
            "created_at",
        )

        read_only_fields = (
            "id",
            "total_price",
            "created_at",
        )

    def get_total_price(self, obj):

        return obj.total_price


class CartSerializer(serializers.ModelSerializer):

    items = CartItemSerializer(
        many=True,
        read_only=True
    )

    total_cart_price = serializers.SerializerMethodField()

    total_items = serializers.SerializerMethodField()

    class Meta:

        model = Cart

        fields = (
            "id",
            "user",
            "items",
            "total_items",
            "total_cart_price",
            "created_at",
        )

        read_only_fields = (
            "user",
            "created_at",
        )

    def get_total_items(self, obj):

        return sum(
            item.quantity
            for item in obj.items.all()
        )

    def get_total_cart_price(self, obj):

        return sum(
            item.total_price
            for item in obj.items.all()
        )

class AddToCartSerializer(serializers.Serializer):

    variant_id = serializers.PrimaryKeyRelatedField(
        queryset=ProductVariant.objects.all(),
        source="variant"
    )

    quantity = serializers.IntegerField(
        min_value=1,
        default=1
    )

    def validate_quantity(self, value):

        if value > 20:
            raise serializers.ValidationError(
                "Maximum quantity allowed is 20."
            )

        return value

    def validate(self, attrs):

        variant = attrs["variant"]
        quantity = attrs["quantity"]

        if variant.stock < quantity:
            raise serializers.ValidationError(
                {
                    "quantity": (
                        "Requested quantity exceeds available stock."
                    )
                }
            )

        return attrs


class UpdateCartItemSerializer(serializers.Serializer):

    quantity = serializers.IntegerField(
        min_value=1,
        max_value=20
    )

    def validate(self, attrs):

        request = self.context.get(
            "request"
        )

        cart_item = self.context.get(
            "cart_item"
        )

        quantity = attrs["quantity"]

        if cart_item.variant.stock < quantity:

            raise serializers.ValidationError(
                {
                    "quantity": (
                        "Requested quantity exceeds stock."
                    )
                }
            )

        return attrs