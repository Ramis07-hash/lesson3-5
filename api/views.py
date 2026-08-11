from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
# Create your views here.
class HelloView(APIView):
    def get(self, request):
        return Response({"message": "я джанго рест фреймворк"})



class Profile(APIView):
    def get(self, request):
        return Response({
            "name": "Ramis",
            "age": 18,
            "group": "39-1B",
        })