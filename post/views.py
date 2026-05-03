from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import Post
from comment.models import Comment
from .forms import PostForm



def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'posts/list.html', {'posts': posts})


def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    comments = post.comments.all().order_by('-created_at')

    return render(request, 'posts/detail.html', {
        'post': post,
        'comments': comments
    })



@login_required
def post_create(request):
    form = PostForm(request.POST or None)

    if form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()
        return redirect('post_list')

    return render(request, 'posts/create.html', {'form': form})



@login_required
def post_update(request, id):
    post = get_object_or_404(Post, id=id)

    if request.user != post.author:
        return redirect('post_list')

    form = PostForm(request.POST or None, instance=post)

    if form.is_valid():
        form.save()
        return redirect('post_detail', id=post.id)

    return render(request, 'posts/update.html', {
        'form': form,
        'post': post
    })


@login_required
def post_delete(request, id):
    post = get_object_or_404(Post, id=id)

    if request.user != post.author:
        return redirect('post_list')

    if request.method == "POST":
        post.delete()
        return redirect('post_list')

    return render(request, 'posts/delete.html', {'post': post})



@login_required
def add_comment(request, id):
    post = get_object_or_404(Post, id=id)

    if request.method == "POST":
        text = request.POST.get('text')

        Comment.objects.create(
            post=post,
            user=request.user,
            text=text
        )

    return redirect('post_detail', id=post.id)