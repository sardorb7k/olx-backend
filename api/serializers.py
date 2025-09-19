from rest_framework import serializers
from blog.models import *
from django.contrib.auth.models import User
from django.contrib.auth import authenticate

class TransportSerializer(serializers.ModelSerializer):
    others = serializers.SerializerMethodField()

    class Meta:
        model = Transport
        fields = '__all__'  

    def get_others(self, obj):
        return {
            "car_model": obj.car_model,
            "year": obj.year,
            "way": obj.way,
            "transmission": obj.transmission,
            "color": obj.color,
            "quality": obj.quality,
            "transport_type": obj.transport_type,
        }
    
class HouseSerializer(serializers.ModelSerializer):
    others = serializers.SerializerMethodField()

    class Meta:
        model = House
        fields = '__all__'  

    def get_others(self, obj):
        return {
            "rooms": obj.rooms,
            "year": obj.year,
            "field": obj.field,
            "floor": obj.floor,
            "height": obj.height,
            "mebel": obj.mebel,
            "quality": obj.quality,
            "house_type": obj.house_type,
        }
    
class BuyumSerializer(serializers.ModelSerializer):
    others = serializers.SerializerMethodField()

    class Meta:
        model = Buyum
        fields = '__all__'  

    def get_others(self, obj):
        return {
            "thing_type": obj.thing_type,
        }

class HayvonSerializer(serializers.ModelSerializer):
    others = serializers.SerializerMethodField()

    class Meta:
        model = Hayvon
        fields = '__all__'  

    def get_others(self, obj):
        return {
            "animal_type": obj.animal_type,
        }

class XizmatSerializer(serializers.ModelSerializer):
    others = serializers.SerializerMethodField()

    class Meta:
        model = Xizmat
        fields = '__all__'  

    def get_others(self, obj):
        return {
            "service_type": obj.service_type,
        }

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password')

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError("This username is already taken.")
        if ' ' in value:
            raise serializers.ValidationError("Username must not contain spaces.")
        return value.lower()

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')

        if not username or not email or not password:
            raise serializers.ValidationError('Username, email, va parol majburiy.')

        user = authenticate(username=username, password=password)
        if user is None or user.email != email:
            raise serializers.ValidationError("Mavjud bo'lmagan username, email, yoki parol.")

        return data