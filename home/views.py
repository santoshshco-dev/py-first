from django.http import HttpResponse

def index(request):
    return HttpResponse("<h1>Hello, World! Welcome to my first django page!<h1>")