from django.shortcuts import render  #html page display
from rest_framework.views import APIView #drf i special class, api banavi saky 
from rest_framework.response import Response  #json data return
from rest_framework import status  #http status code mate

from .serializers import RegisterSerializer  #current file mathi serializer imort kare

# Create your views here.

class RegisterView(APIView):

    permission_classes = []

    def post(self, request):

        serializer = RegisterSerializer(
            data=request.data
        )

        if serializer.is_valid():

            user = serializer.save()

            return Response(
                {
                    "success": True,
                    "message": "User registered successfully",
                    "data": {
                        "id": user.id,
                        "username": user.username,
                        "email": user.email,
                        "role": user.role,
                    }
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            {
                "success": False,
                "errors": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )