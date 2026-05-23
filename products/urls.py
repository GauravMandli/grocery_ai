from django.urls import path

from .views import (
    ProductCreateView,
    ProductListView,
    ProductDetailView,
    ProductUpdateView,
    ProductDeleteView,
    VariantCreateView,      
)

urlpatterns = [

    path(
        "",
        ProductListView.as_view(),
        name="product-list",
    ),

    path(
        "create/",
        ProductCreateView.as_view(),
        name="product-create",
     ),

    path(
        "variant/create/",
        VariantCreateView.as_view(),
        name="variant-create",
    ),

    path(
        "update/<slug:slug>/",
        ProductUpdateView.as_view(),
        name="product-update",
    ),
    
    path(
        "delete/<slug:slug>/",
        ProductDeleteView.as_view(),
        name="product-delete",
    ),
    
    path(
        "<slug:slug>/",
        ProductDetailView.as_view(),
        name="product-detail",
    ),
]