from django.shortcuts import render, redirect, get_object_or_404
from .models import Post, Comment
from .forms import PostForm, CommentForm

def posts(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'twitter_app/posts.html', {'posts': posts})

def create_post(request):
    post_form = PostForm()

    if request.method == 'POST':
        post_form = PostForm(request.POST, request.FILES)
        if post_form.is_valid():
            post = post_form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('posts')

    return render(request, 'twitter_app/create_post.html', {'post_form': post_form})

# def posts(request):
#     posts = Post.objects.all().order_by('-created_at')
#     post_form = PostForm()
#
#     if request.method == 'POST':
#         if not request.user.is_authenticated:
#             return redirect('register')
#         post_form = PostForm(request.POST, request.FILES)
#         if post_form.is_valid():
#             post = post_form.save(commit=False)
#             post.user = request.user
#             post.save()
#             return redirect('posts')
#
#     return render(request, 'twitter_app/posts.html', {'posts': posts, 'post_form': post_form})

def post_detail(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    comment_form = CommentForm()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            return redirect('register')
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.user = request.user
            comment.post = post
            comment.save()
            return redirect('post_detail', post_id=post_id)

    context = {'post': post,
               'comment_form': comment_form,
               'comments': post.comments.all(),
               }

    return render(request, 'twitter_app/post_detail.html', context)
