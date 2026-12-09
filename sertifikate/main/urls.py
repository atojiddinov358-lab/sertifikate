from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('details/<int:id>/', views.details, name='details'),
    path('add/', views.add_user, name='add_user'),
    path('edit/<int:id>/', views.edit_user, name='edit_user'),
    path('delete/<int:id>/', views.delete_user, name='delete_user'),
    path('phone/add/<int:id>/', views.add_phone, name='add_phone'),
    path('phone/delete/<int:id>/', views.delete_phone, name='delete_phone'),
]
