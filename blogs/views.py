from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EditPostForm, NewPostForm
from .models import BlogPost


AUTHOR_NAME = "王祺贤"
AUTHOR_BIO = "一名深圳大学人工智能大二学生，在这里记录学习心得、校园观察和自己做过的小作品。"


def index(request):
    """Public homepage: intro + all posts ordered by date, no login needed."""
    posts = BlogPost.objects.select_related("owner").all()
    return render(
        request,
        "blogs/index.html",
        {
            "posts": posts,
            "author_name": AUTHOR_NAME,
            "author_bio": AUTHOR_BIO,
        },
    )


def post_detail(request, post_id):
    """Public full-text page reachable from each post title."""
    post = get_object_or_404(BlogPost, pk=post_id)
    return render(request, "blogs/post_detail.html", {"post": post})


@login_required(login_url="login")
def new_post(request):
    """Create ONE new post and set its owner to the signed-in user."""
    form = NewPostForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        post = form.save(commit=False)  # build object without saving
        post.owner = request.user       # owner comes from the session, never from input
        post.save()                     # INSERT a new record
        return redirect("blogs:index")
    return render(request, "blogs/new_post.html", {"form": form})


@login_required(login_url="login")
def edit_post(request, post_id):
    """Update the SAME post; ownership is checked BEFORE processing the form."""
    post = get_object_or_404(BlogPost, pk=post_id)
    if post.owner != request.user:
        return HttpResponseForbidden("只有作者本人可以修改这篇文章。")

    form = EditPostForm(request.POST or None, instance=post)
    if request.method == "POST" and form.is_valid():
        form.save()  # UPDATE the existing record; owner and date_added unchanged
        return redirect("blogs:index")
    return render(request, "blogs/edit_post.html", {"form": form, "post": post})
