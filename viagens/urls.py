from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('favoritar/<int:id>/', views.favoritar, name='favoritar'),
]