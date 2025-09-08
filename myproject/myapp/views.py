from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User


class SignupAPI(APIView):
    def post(self,request):
        username=request.data.get('username')
        email=request.data.get('email')
        password=request.data.get('password')
        
        if not username or not password:
            return Response({"ERROR" : "INVALID USERNAME OR PASSWORD"} , status=400)
        
        if User.objects.filter(username=username).exists():
            return Response({"MESSAGE" : "ALREADY EXISTS "} , status=401)
        
        if User.objects.filter(email=email).exists():
            return Response({"MESSAGE" : "ALREADY EXISTS "} , status=402)    
        
        
        user=User.objects.create_user(username=username,password=password,email=email)
        return Response({"MESSAGE":"SUCCESSFULLY CREATED"} , status=201)
    
