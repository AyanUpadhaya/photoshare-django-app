from django.urls import path
from . import views

app_name = 'accounts'

urlpatterns = [
    path('login/', views.loginView, name='login'),
    path('register/', views.register, name='register'),
    path('logout/', views.logOutView, name='logout'),
    path('profile/edit/', views.edit_profile, name='profile_edit'),
    path('profile/<str:username>/follow/', views.toggle_follow, name='toggle_follow'),
    path('profile/<str:username>/', views.profile_detail, name='profile'),
]
