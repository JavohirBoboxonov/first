from rest_framework import serializers
from django.contrib.auth import authenticate
from rest_framework.exceptions import AuthenticationFailed
from .models import *

from rest_framework import serializers, status
from .models import CustomUser
from rest_framework.exceptions import ValidationError

class SignUpSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)
    confirm_password = serializers.CharField(write_only=True, required=True)
    
    class Meta:
        model = CustomUser
        fields = '__all__'
        
    def validate(self, data):
        password = data.get('password', None)
        confirm_password = data.get('confirm_password', None)
        
        if password is None or confirm_password is None or password != confirm_password:
            response = {
                'status': status.HTTP_400_BAD_REQUEST,
                'message': 'Parollar mos emas yoki xato kiritildi'
            }
            raise ValidationError(response)
        if len([i for i in password if i == ' ']) > 0:
            response = {
                'status': status.HTTP_400_BAD_REQUEST,
                'message': 'Parollar xato kiritildi'
            }    
            raise ValidationError(response)
        return data
    
    def validate_username(self, username):
        if len(username) < 6:
            raise ValidationError({'message': 'Username kamida 7 ta bolishi kerak'})
        elif not username.isalnum():
            raise ValidationError({'message': 'Username da ortiqcha belgilar bolmasligi kerak'})
        elif username[0].isdigit():
            raise ValidationError({'message': 'Username raqam bilan boshlanmasin'})
        return username
    
    def create(self, validated_data):
        validated_data.pop('conf_password')
        
        user = CustomUser.objects.create_user(
            **validated_data
        )
        return user

class SignInSerializer(serializers.Serializer):
    username = serializers.CharField(write_only = True)
    password = serializers.CharField(write_only = True, style = {'input_type': 'password'})
    
    def validate(self, data):
        username = data.get('username')
        password = data.get('password')

        if username and password:
            user = authenticate(username=username, password=password)

            if not user:
                raise AuthenticationFailed('Username yoki Parol Xato!')
            
            if not user.is_active:
                raise AuthenticationFailed("Foydalanuvchi akkaunti faol emas")
        else:
            raise serializers.ValidationError("Username va Parolni Kiritish Shart")

        data['user'] = user
        return data