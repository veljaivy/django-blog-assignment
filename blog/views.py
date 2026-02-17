from django.shortcuts import render
<<<<<<< HEAD
from .models import Post

def post_list(request):
    posts = Post.objects.all()
    return render(request, 'blog/post_list.html', {'posts': posts})


=======

# Create your views here.
>>>>>>> 446852112c5884dec6c17c3b3f08b4fb9f6763aa
