from django.contrib import messages
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404

from posts.models import Post
from .forms import CustomUserCreationForm, CustomLoginForm, ProfileEditForm
from .models import Profile, Follow


def loginView(request):
    if request.method == 'POST':
        form = CustomLoginForm(request, data=request.POST)
        if form.is_valid():
            auth_login(request, form.get_user())
            return redirect('posts:post_list')
    else:
        form = CustomLoginForm()
    return render(request, 'accounts/login.html', {'form': form})


def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('accounts:login')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})


def logOutView(request):
    auth_logout(request)
    return redirect('accounts:login')


def get_or_create_profile(user):
    profile, _ = Profile.objects.get_or_create(user=user)
    return profile


def profile_detail(request, username):
    profile_user = get_object_or_404(User, username=username)
    profile = get_or_create_profile(profile_user)
    posts = Post.objects.filter(author=profile_user).order_by('-created_at')
    follower_count = Follow.objects.filter(following=profile_user).count()
    following_count = Follow.objects.filter(follower=profile_user).count()
    is_own_profile = request.user.is_authenticated and request.user == profile_user
    is_following = False
    if request.user.is_authenticated and not is_own_profile:
        is_following = Follow.objects.filter(follower=request.user, following=profile_user).exists()
    return render(
        request,
        'accounts/profile_detail.html',
        {
            'profile': profile,
            'posts': posts,
            'follower_count': follower_count,
            'following_count': following_count,
            'is_own_profile': is_own_profile,
            'is_following': is_following,
        },
    )


@login_required
def edit_profile(request):
    profile = get_or_create_profile(request.user)
    if request.method == 'POST':
        form = ProfileEditForm(request.POST, request.FILES, instance=profile, user=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated.')
            return redirect('accounts:profile', username=request.user.username)
    else:
        form = ProfileEditForm(instance=profile, user=request.user)
    return render(request, 'accounts/profile_edit.html', {'form': form, 'profile': profile})


@login_required
def toggle_follow(request, username):
    target_user = get_object_or_404(User, username=username)
    if request.user == target_user:
        return redirect('accounts:profile', username=username)

    follow, created = Follow.objects.get_or_create(follower=request.user, following=target_user)
    if not created:
        follow.delete()
        messages.success(request, f'You have unfollowed {target_user.username}.')
    else:
        messages.success(request, f'You are now following {target_user.username}.')
    return redirect('accounts:profile', username=username)
