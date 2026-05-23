from django.urls import path

from .views import AddToCartView,CartView,RemoveCartItemView, UpdateCartItemView

urlpatterns = [

    path(
        "add/",
        AddToCartView.as_view(),
        name="add-to-cart",
    ),
    path(
        "",
        CartView.as_view(),
        name="cart-detail",
    ),
    path(
        "remove/<int:item_id>/",
        RemoveCartItemView.as_view(),
        name="remove-cart-item",
    ),
    path(
        "update/<int:item_id>/",
        UpdateCartItemView.as_view(),
        name="update-cart-item",
    ),
]