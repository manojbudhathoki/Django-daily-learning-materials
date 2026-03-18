from multiprocessing import context

from django.shortcuts import render
from django.http import HttpResponse, JsonResponse

# Create your views here.
def Helloworld(request):
    return HttpResponse("helloworld")

def home(request):
    return HttpResponse("<h1 style='color: blue;'>home</h1>")

def json(request):
    return HttpResponse("{'name': 'john', 'age': 30, 'city': 'new york'}")

def json_response(request): #json can automatically convert upper case keys to lower case, so we can use any case for the keys in the dictionary
    my_response = {'name': 'john', 'age': 30, 'city': 'new york', 'hobbies': ['reading', 'traveling', 'cooking']}
    return JsonResponse(my_response) #sir said to use JsonResponse instead of HttpResponse for json data, it will automatically convert the dictionary to json format and set the content type to application/json


def template_helloworld(request):
    context = {
        'name': 'john',
        'student_id': 12345,
        'Message': 'Hello, welcome to my website!',
        'status': 'active',
    }
    return render(request, 'index.html', context)


def hello(request):
    context = {}
    return render(request, 'to_do/hello.html', context) #sir said to use render function to render the template, it will automatically look for the template in the templates folder and pass the context



