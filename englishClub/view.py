from django.http  import HttpResponse
from django.shortcuts import render



def about(request):
    return HttpResponse('Hello, world. welcome to about page thank you!....<br><br>')
# def all(request):
#     return HttpResponse('Hello world , This is Pramod Jii Thanks all of You <br><br>')


def all(request):
    return render(request, 'all.html')