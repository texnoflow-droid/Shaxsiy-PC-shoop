from django.urls import path
from . import views

app_name = 'computers'

urlpatterns = [
    path('', views.computer_list, name='computer_list'),
    path('create/', views.computer_create, name='computer_create'),
    path('<int:pk>/', views.computer_detail, name='computer_detail'),
    path('<int:pk>/update/', views.computer_update, name='computer_update'),
    path('<int:pk>/delete/', views.computer_delete, name='computer_delete'),
]
