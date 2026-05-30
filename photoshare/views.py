from django.shortcuts import render, redirect

def home(request):
    if request.user.is_authenticated:
        return redirect('posts:post_list')
    return render(request, 'index.html')

def dashboard(request):
    return render(request, 'dashboard.html')