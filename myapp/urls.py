from django.urls import path
from myapp import views


urlpatterns = [
    path('Registration/', views.Registration.as_view()),
    path('Login/', views.LoginAPI.as_view()),
    path('User/', views.UserAPI.as_view()),
    path('Logout/', views.LogoutAPI.as_view()),
]