from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Count

from .forms import PostForm
from .models import Post, Tag

@login_required
def post_list(request):
    posts = Post.objects.select_related('author').prefetch_related('tags').all()
    # get popular tags based on post count
    tags = Tag.objects.annotate(post_count=Count('posts')).order_by('-post_count')[:8]
    return render(request, 'posts/post_list.html', {'posts': posts, 'tags': tags})

@login_required
def post_detail(request, pk):
    post = get_object_or_404(Post.objects.select_related('author').prefetch_related('tags'), pk=pk)
    return render(request, 'posts/post_detail.html', {'post': post})


@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            form.save_m2m()
            return redirect('posts:post_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'posts/post_create.html', {'form': form})
