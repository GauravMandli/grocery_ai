from django.shortcuts import render

from django.db import transaction

from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.exceptions import ValidationError

from .models import Cart, CartItem
from .serializers import (
    AddToCartSerializer,
    CartSerializer,
    UpdateCartItemSerializer,
)

from products.models import ProductVariant

from django.db.models import Prefetch
from rest_framework import status
from rest_framework.exceptions import NotFound
from .models import CartItem

# Create your views here.

class AddToCartView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    @transaction.atomic
    def post(self, request):

        serializer = AddToCartSerializer(
            data=request.data
        )

        serializer.is_valid(
            raise_exception=True
        )

        variant = serializer.validated_data[
            "variant"
        ]

        quantity = serializer.validated_data[
            "quantity"
        ]

        if variant.stock < quantity:

            raise ValidationError(
                {
                    "quantity": (
                        "Insufficient stock available."
                    )
                }
            )

        cart, _ = Cart.objects.get_or_create(
            user=request.user
        )

        cart_item, created = CartItem.objects.get_or_create(
            cart=cart,
            variant=variant,
            defaults={
                "quantity": quantity
            }
        )

        if not created:

            new_quantity = (
                cart_item.quantity + quantity
            )

            if variant.stock < new_quantity:

                raise ValidationError(
                    {
                        "quantity": (
                            "Total quantity exceeds stock."
                        )
                    }
                )

            cart_item.quantity = new_quantity

            cart_item.save(
                update_fields=["quantity"]
            )

        return Response(
            {
                "success": True,
                "message": "Item added to cart.",
                "data": CartSerializer(cart).data
            },
            status=status.HTTP_200_OK
        )



class CartView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    def get(self, request):

        cart, _ = Cart.objects.prefetch_related(
            Prefetch(
                "items",
                queryset=CartItem.objects.select_related(
                    "variant",
                    "variant__product"
                )
            )
        ).get_or_create(
            user=request.user
        )

        serializer = CartSerializer(cart)

        return Response(
            {
                "success": True,
                "message": "Cart fetched successfully.",
                "data": serializer.data
            },
            status=status.HTTP_200_OK
        )
    
class RemoveCartItemView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    @transaction.atomic
    def delete(self, request, item_id):

        try:

            cart = request.user.cart

        except Exception:

            raise NotFound(
                detail="Cart not found."
            )

        cart_item = cart.items.filter(
            id=item_id
        ).first()

        if not cart_item:

            raise NotFound(
                detail="Cart item not found."
            )

        cart_item.delete()

        return Response(
            {
                "success": True,
                "message": (
                    "Item removed from cart successfully."
                )
            },
            status=status.HTTP_200_OK
        )
    



class UpdateCartItemView(APIView):

    permission_classes = [
        IsAuthenticated
    ]

    @transaction.atomic
    def patch(self, request, item_id):

        try:

            cart = request.user.cart

        except Exception:

            raise NotFound(
                detail="Cart not found."
            )

        cart_item = cart.items.select_related(
            "variant"
        ).filter(
            id=item_id
        ).first()

        if not cart_item:

            raise NotFound(
                detail="Cart item not found."
            )

        serializer = UpdateCartItemSerializer(
            data=request.data,
            context={
                "cart_item": cart_item,
                "request": request,
            }
        )

        serializer.is_valid(
            raise_exception=True
        )

        cart_item.quantity = serializer.validated_data[
            "quantity"
        ]

        cart_item.save(
            update_fields=["quantity"]
        )

        return Response(
            {
                "success": True,
                "message": (
                    "Cart item updated successfully."
                )
            },
            status=status.HTTP_200_OK
        )