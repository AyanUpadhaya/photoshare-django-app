from django.urls import path
from . import views

app_name = 'posts'

urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('create/', views.create_post, name='post_create'),
    path('<int:pk>/', views.post_detail, name='post_detail'),
]
