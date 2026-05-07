from django.shortcuts import render

def home(request):
    return render(request, 'myapp/home.html')

def base(request):
    return render(request, 'myapp/base.html')

def auth_view(request):
    return render(request, 'myapp/auth.html')

def login_view(request):
    return render(request, 'myapp/login.html')

def signup_view(request):
    return render(request, 'myapp/signup.html')

def instructor_dashboard_view(request):
    return render(request, 'myapp/instructor_dashboard.html')

def user_dashboard_view(request):
    return render(request, 'myapp/user_dashboard.html')

def user_profile_view(request):
    return render(request, 'myapp/user_profile.html')

def instructor_profile_view(request):
    return render(request, 'myapp/instructor_profile.html')

def about_view(request):
    return render(request, 'myapp/about.html')
