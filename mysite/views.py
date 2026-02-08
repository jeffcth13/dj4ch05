from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def homepage(request):
    return HttpResponse("Hello, welcome to the homepage!")

def about(request, author_no):
    html = "<h2>Here is Author:{}'s about page!</h2><hr />".format(author_no)
    return HttpResponse(html)

def listing(request, year, month, day):
    html = "<h2>List Datte is {}/{}/{}</h2><hr />".format(year, month, day)
    return HttpResponse(html)

def post(request, year, month, day, post_num):
    html = "<h2>{}/{}/{}/:Post Nuumber: {}</h2><hr />".format(year, month, day, post_num)
    return HttpResponse(html)