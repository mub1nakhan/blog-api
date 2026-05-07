from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import generics, status
from users.serializers import MyUserCreatSerializer
from rest_framework_simplejwt.tokens import RefreshToken
from drf_spectacular.utils import extend_schema, OpenApiParameter, OpenApiExample



class MeView(APIView):
    def get(self, request):
        if request.user.is_authenticated:
            return Response(
                {
                    'username': 'siz tizimga kirgansiz',
                    'user' : request.user.email
                },
                status=200
            )
        
        return Response(
            {
                'message': 'siz tizimga kirmagansiz!'
                
            },
            status=400
        )
        



class RegisterView(generics.CreateAPIView):
    serializer_class = MyUserCreatSerializer
    
    @extend_schema(
        summary='Register new user',
        description='Yangi userlarni royxatdan otkazish. Hech qanday OTP talab qilinmaydi!',
        responses={200: MyUserCreatSerializer()}
    )
    
    def post(self, request, *args,  **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        user = serializer.save()
        token = RefreshToken.for_user(user)
        
        return Response(
            {
                'user': MyUserCreatSerializer(user).data,
                'refresh':str(token),
                'access': str(token.access_token)
                
                },
            status=201
        )
        
        
        