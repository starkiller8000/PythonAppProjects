from django.http import HttpResponseRedirect
from django.shortcuts import render
from blog.models import Post, Comment
from blog.forms import CommentForm
# Create your views here.
# - blog_index() will display a list of all your posts.
# - blog_detail() will display the full post. Later, this view 
# will also show existing comments and a form to allow users 
# to create new comments.
# - blog_category() will be similar to blog_index, but the posts shown 
# will only be of a specific category that the user chooses.

def blog_index(request):
    posts = Post.objects.all().order_by("-created_on") # obtain a Queryset containing all the posts in the database
    # get the recently created posts first
    context = {
        "posts": posts,
    }
    return render(request, "blog/index.html", context)
    #render a template named index.html

def blog_category(request, category):
    posts = Post.objects.filter(
        categories__name__contains=category
    ).order_by("-created_on")
    context = {
        "category": category,
        "posts": posts
    }
    return render(request, "blog/category.html", context)

def blog_detail(request, pk):
    post = Post.objects.get(pk=pk)

    form = CommentForm()
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = Comment(
                author=form.cleaned_data["author"],
                body=form.cleaned_data["body"],
                post=post
            )
            comment.save()
            return HttpResponseRedirect(request.path_info)

    comments = Comment.objects.filter(post=post)
    context = {
        "post": post,
        "comments": comments,
        "form": CommentForm(),
    }

    return render(request, "blog/detail.html", context)

# When a user visits a page containing a form, they send a GET request to the server. 
# In this case, there’s no data entered in the form, so you just want to render the form and display it.
# When a user enters information and clicks the Submit button, 
# they send a POST request, containing the data submitted with the form, to the server. 
# At this point, the data goes for processing, and two things can happen:
# - The form is valid, and the user is redirected to the next page.
# - The form is invalid, and the empty form shows up once again. The user is back at step 1, and the process repeats.