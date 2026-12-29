from django.shortcuts import render
from datetime import datetime

def blog_details(request):
    post = {
        "Title": "My second templates post",
        "description": "Django is a High level Python framework ",
        "Author": None,
        "created_at" : datetime(2014,3,15,10,30),
        "comments_count" : 4,
        "Tags" : ["Django" , "Python" , "Web Developement"],
        "price" : 100,
        "Number" : 10,
    }

    return render(request,"blog/blog_details.html",{"post":post})

# Create your views here.
