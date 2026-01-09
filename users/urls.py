from django.urls import path
from . import views

urlpatterns = [
    path('', views.register, name='register'),
    path('list/', views.user_list, name='list'),
    path('edit/<int:id>/', views.edit_user, name='edit'),
    path('delete/<int:id>/', views.delete_user, name='delete'),
]