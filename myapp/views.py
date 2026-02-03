from django.shortcuts import render
from myapp.models import User
from myapp.serializers import UserSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import AuthenticationFailed
import datetime,jwt
# Create your views here.
class Registration(APIView):
    def post(self,request):
        obj=UserSerializer(data=request.data)
        if obj.is_valid(raise_exception=True):
            obj.save()
            return Response({"New User":obj.data})

class LoginAPI(APIView):
    def post(self,request):
        uname=request.data["email"]
        pswd=request.data["password"]

        x=User.objects.filter(email=uname).first()# first : to take it first
        if x is None:
            raise AuthenticationFailed("Email not found")
        if not x.check_password(pswd):
            raise AuthenticationFailed("Incorrect Password")   
        # else:
        #     return Response({"message":"Login Success"})  
        payload={
            "id":x.id,
            "exp":datetime.datetime.utcnow()+datetime.timedelta(minutes=60),
            "iat":datetime.datetime.utcnow()    #issued at which time
        }   
        token=jwt.encode(payload,'secret',algorithm='HS256')    
        result=Response()
        result.set_cookie(key='jwt',value=token,httponly=True)    
        result.data={
            'your token is ':token
        }   
        return result


class UserAPI(APIView):#decoding token
    def get(self,request):
        token=request.COOKIES.get('jwt')
        if not token:
            raise AuthenticationFailed("Unauthenticated")
        try:
            payload=jwt.decode(token,'secret',algorithms=['HS256'])
        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed("Unauthenticated")    
        user=User.objects.filter(id=payload['id']).first()
        serializer=UserSerializer(user)
        return Response(serializer.data)
class LogoutAPI(APIView):
    def post(self,request):
        response=Response()
        response.delete_cookie('jwt')
        response.data={
            "Logout":"Success"
        }    
        return response
