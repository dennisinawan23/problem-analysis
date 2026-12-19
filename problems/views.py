from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello, Welcome to Problem Solving app  !")
