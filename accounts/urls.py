from django.urls import path
from .views import RegisterView
from rest_framework_simplejwt.views import (
    TokenObtainPairView, # User login kare tyare, Access token + Refresh token aape che
    TokenRefreshView,  # Refresh token thi, Navo access token generate kare che
    )#JWT authentication login and token refress mate thay che

urlpatterns = [

    path(
        "register/",
         RegisterView.as_view(),
         name="register",
         ),

    path(
        "login/",
        TokenObtainPairView.as_view(),
        name="login",
        ),

    path(
        "refresh/",
        TokenRefreshView.as_view(),
        name="token_refresh",
    ),

]