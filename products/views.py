from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .models import Product
from .serializers import ProductSerializer
from rest_framework.permissions import IsAuthenticated
from .permissions import IsVendor
from .serializers import CreateProductSerializer
from .serializers import CreateVariantSerializer
from .models import ProductVariant
from rest_framework.exceptions import PermissionDenied

# Create your views here.
class ProductListView(generics.ListAPIView):

    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

    queryset = Product.objects.select_related(
        "vendor",
        "category"
    ).prefetch_related(
        "variants"
    ).filter(
        is_available=True
    )


class ProductDetailView(generics.RetrieveAPIView):

    serializer_class = ProductSerializer
    permission_classes = [AllowAny]

    queryset = Product.objects.select_related(
        "vendor",
        "category"
    ).prefetch_related(
        "variants"
    ).filter(
        is_available=True
    )

    lookup_field = "slug"



class ProductCreateView(generics.CreateAPIView):

    queryset = Product.objects.all()

    serializer_class = CreateProductSerializer

    permission_classes = [
        IsAuthenticated,
        IsVendor,
    ]

    def perform_create(self, serializer):

        serializer.save(
            vendor=self.request.user
        )

class ProductUpdateView(generics.UpdateAPIView):

    serializer_class = CreateProductSerializer

    permission_classes = [
        IsAuthenticated,
        IsVendor,
    ]

    lookup_field = "slug"

    def get_queryset(self):

        return Product.objects.filter(
            vendor=self.request.user
        )


class ProductDeleteView(generics.DestroyAPIView):

    queryset = Product.objects.all()

    permission_classes = [
        IsAuthenticated,
        IsVendor,
    ]

    lookup_field = "slug"

    def get_queryset(self):

        return Product.objects.filter(
            vendor=self.request.user
        )

class VariantCreateView(generics.CreateAPIView):

    queryset = ProductVariant.objects.all()

    serializer_class = CreateVariantSerializer

    permission_classes = [
        IsAuthenticated,
        IsVendor,
    ]

    def perform_create(self, serializer):

        product = serializer.validated_data["product"]

        if product.vendor != self.request.user:
            raise PermissionDenied(
                "You can only add variants to your own products."
            )

        serializer.save()