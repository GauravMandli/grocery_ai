from rest_framework import serializers

from .models import (
    Category,
    Product,
    ProductVariant,
)

class CategorySerializer(serializers.ModelSerializer):

    class Meta:
        model = Category
        fields = (
            "id",
            "name",
        )


class ProductVariantSerializer(serializers.ModelSerializer):

    class Meta:
        model = ProductVariant
        fields = (
            "id",
            "weight",
            "price",
            "stock",
        )


class ProductSerializer(serializers.ModelSerializer):

    category = CategorySerializer(
        read_only=True
    )

    variants = ProductVariantSerializer(
        many=True,
        read_only=True
    )

    vendor = serializers.StringRelatedField()

    image = serializers.ImageField(
        read_only=True
    )

    class Meta:

        model = Product

        fields = (
            "id",
            "vendor",
            "category",
            "name",
            "slug",
            "description",
            "image",
            "product_type",
            "price_per_kg",
            "is_available",
            "variants",
            "created_at",
        )

        read_only_fields = (
            "slug",
            "created_at",
        )

class CreateProductSerializer(serializers.ModelSerializer):

    class Meta:

        model = Product

        fields = (
            "category",
            "name",
            "description",
            "image",
            "product_type",
            "price_per_kg",
            "is_available",
        )

    def validate_name(self, value):

        if len(value) < 3:
            raise serializers.ValidationError(
                "Product name must be at least 3 characters long."
            )

        return value

    def validate(self, attrs):

        product_type = attrs.get("product_type")
        price_per_kg = attrs.get("price_per_kg")

        if (
            product_type == "dynamic"
            and not price_per_kg
        ):
            raise serializers.ValidationError(
                {
                    "price_per_kg":
                    "This field is required for dynamic products."
                }
            )

        return attrs
    


class CreateVariantSerializer(serializers.ModelSerializer):

    class Meta:

        model = ProductVariant

        fields = (
            "product",
            "weight",
            "price",
            "stock",
            "expiry_date",
        )

    def validate_price(self, value):

        if value <= 0:
            raise serializers.ValidationError(
                "Price must be greater than zero."
            )

        return value

    def validate_stock(self, value):

        if value < 0:
            raise serializers.ValidationError(
                "Stock cannot be negative."
            )

        return value

    def validate_weight(self, value):

        if len(value) < 2:
            raise serializers.ValidationError(
                "Invalid weight format."
            )

        return value