from django.urls import path
from . import views

app_name = 'loja' 

urlpatterns = [
    path('', views.loja_index, name='index'), 
    
    path('produtos/', views.produtos, name='produtos'), 
]