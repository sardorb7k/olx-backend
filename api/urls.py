from django.urls import path
from .views import *

urlpatterns = [
    path('category/', CategoryView.as_view()),
    path('category/transport/', TransportView.as_view()),
    path('category/kochmas-mulk/', HouseView.as_view()),
    path('category/buyumlar/', BuyumView.as_view()),
    path('category/hayvonlar/', HayvonView.as_view()),
    path('category/xizmatlar/', XizmatView.as_view()),
    path('category/transport/<slug:slug>/', SearchTransportView.as_view()),
    path('category/kochmas-mulk/<slug:slug>/', SearchHouseView.as_view()),
    path('category/buyumlar/<slug:slug>/', SearchBuyumView.as_view()),
    path('category/hayvonlar/<slug:slug>/', SearchHayvonView.as_view()),
    path('category/xizmatlar/<slug:slug>/', SearchXizmatView.as_view()),
    path('search/', SearchAllView.as_view(), name='search-all'),
    path('category/<slug:category_slug>/<slug:slug>/increment-watches/', increment_watches, name='increment-watches'),
    path('signup/', SignupView.as_view()),
    path('login/', LoginView.as_view()),
]
