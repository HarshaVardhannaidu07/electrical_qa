"""
URL configuration for electrical Q&A REST API.
"""
from django.contrib import admin
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from qa import views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Authentication
    path('api/auth/register/', views.register_user, name='register'),
    path('api/auth/login/', TokenObtainPairView.as_view(), name='login'),
    path('api/auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/auth/user/', views.current_user, name='current_user'),
    
    # Questions
    path('api/questions/', views.user_questions, name='user_questions'),
    path('api/questions/create/', views.create_question, name='create_question'),
    path('api/questions/<int:question_id>/', views.question_detail, name='question_detail'),
]
