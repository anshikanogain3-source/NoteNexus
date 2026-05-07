from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('auth/', views.auth_view, name='auth'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('instructor/', views.instructor_dashboard_view, name='instructor'),
    path('user/', views.user_dashboard_view, name='user'),
    path('user/profile/', views.user_profile_view, name='user_profile'),
    path('instructor/profile/', views.instructor_profile_view, name='instructor_profile'),
    path('about/', views.about_view, name='about'),
]