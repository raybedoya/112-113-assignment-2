from django.shortcuts import render
from django.views.generic import (
    ListView
)
from .models import Post

class PostListView(ListView):
    template_name = "posts/list.html"
    model = Post
    context_object_name = "post_list"

class PostDetailView(DetailView):
    model = Post
    template_name = "post_detail.html"

class PostCreateView(CreateView):
    model = Post
    template_name = "post_new.html"
    fields = ["title", "body"]

class PostUpdateView(UpdateView):
    model = Post
    template_name = "post_edit.html"
    fields = ["title", "body"]

class PostDeleteView(DeleteView):
    model = Post
    template_name = "post_delete.html"

from django.shortcuts import render
from django.contrib.auth.views import LoginView
from .forms import CrispyLoginForm

class CustomLoginView(LoginView):
    authentication_form = CrispyLoginForm
    template_name = "registration/login.html"

