from rest_framework import generics, status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView
from django.contrib.auth import authenticate, login as django_login
from blog.models import *
from .serializers import *
from rest_framework import status
from rest_framework.decorators import api_view
from django.shortcuts import get_object_or_404
from .pagination import CustomPageNumberPagination

class TransportView(generics.ListCreateAPIView):
    queryset = Transport.objects.all().order_by('-created_at')
    serializer_class = TransportSerializer
    pagination_class = CustomPageNumberPagination

class HouseView(generics.ListCreateAPIView):
    queryset = House.objects.all().order_by('-created_at')
    serializer_class = HouseSerializer
    pagination_class = CustomPageNumberPagination

class BuyumView(generics.ListCreateAPIView):
    queryset = Buyum.objects.all().order_by('-created_at')
    serializer_class = BuyumSerializer
    pagination_class = CustomPageNumberPagination

class HayvonView(generics.ListCreateAPIView):
    queryset = Hayvon.objects.all().order_by('-created_at')
    serializer_class = HayvonSerializer
    pagination_class = CustomPageNumberPagination

class XizmatView(generics.ListCreateAPIView):
    queryset = Xizmat.objects.all().order_by('-created_at')
    serializer_class = XizmatSerializer
    pagination_class = CustomPageNumberPagination

class SearchTransportView(generics.RetrieveAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer
    lookup_field = 'slug'

class SearchHouseView(generics.RetrieveAPIView):
    queryset = House.objects.all()
    serializer_class = HouseSerializer
    lookup_field = 'slug'

class SearchXizmatView(generics.RetrieveAPIView):
    queryset = Xizmat.objects.all()
    serializer_class = XizmatSerializer
    lookup_field = 'slug'

class SearchHayvonView(generics.RetrieveAPIView):
    queryset = Hayvon.objects.all()
    serializer_class = HayvonSerializer
    lookup_field = 'slug'

class SearchBuyumView(generics.RetrieveAPIView):
    queryset = Buyum.objects.all()
    serializer_class = BuyumSerializer
    lookup_field = 'slug'

class CategoryView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class SearchAllView(generics.GenericAPIView):
    pagination_class = CustomPageNumberPagination

    def get_queryset(self):
        return []

    def get(self, request, *args, **kwargs):
        title = request.query_params.get('title', '')

        results = {
            'transport': Transport.objects.filter(title__icontains=title).order_by('-created_at'),
            'kochmas-mulk': House.objects.filter(title__icontains=title).order_by('-created_at'),
            'buyumlar': Buyum.objects.filter(title__icontains=title).order_by('-created_at'),
            'hayvonlar': Hayvon.objects.filter(title__icontains=title).order_by('-created_at'),
            'xizmatlar': Xizmat.objects.filter(title__icontains=title).order_by('-created_at'),
        }

        serializers = {
            'transport': TransportSerializer,
            'kochmas-mulk': HouseSerializer,
            'buyumlar': BuyumSerializer,
            'hayvonlar': HayvonSerializer,
            'xizmatlar': XizmatSerializer,
        }

        combined_results = []
        
        for category, queryset in results.items():
            serializer = serializers[category](queryset, many=True)
            for item in serializer.data:
                item['category'] = category
                item['created_at'] = queryset.get(pk=item['id']).created_at  
                combined_results.append(item)

        combined_results.sort(key=lambda x: x['created_at'], reverse=True)

        paginator = CustomPageNumberPagination()
        page = paginator.paginate_queryset(combined_results, request)

        return paginator.get_paginated_response(page)

@api_view(['POST'])
def increment_watches(request, category_slug, slug):
    model_map = {
        'kochmas-mulk': House,
        'transport': Transport,
        'buyumlar': Buyum,
        'hayvonlar': Hayvon,
        'xizmatlar': Xizmat,
    }
    
    model_class = model_map.get(category_slug)
    
    if not model_class:
        return Response({"error": "Invalid category"}, status=400)
    
    try:
        obj = get_object_or_404(model_class, slug=slug)
        obj.watches += 1
        obj.save(update_fields=['watches'])
        return Response({'watches': obj.watches})
    except Exception as e:
        return Response({"error": str(e)}, status=500)

class SignupView(generics.CreateAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]


class LoginView(APIView):
    def post(self, request, *args, **kwargs):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            username = serializer.validated_data.get('username')
            password = serializer.validated_data.get('password')
            
            user = authenticate(username=username, password=password)

            if user:
                django_login(request, user)
                return Response({"message": "Logged in successfully"}, status=status.HTTP_200_OK)
            else:
                return Response({"error": "Invalid username or password"}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)