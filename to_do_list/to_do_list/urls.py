"""
URL configuration for to_do_list project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django import views
from django.contrib import admin
from django.urls import path
from firstweb import views #views added to the imports
#from firstweb.views import Helloworld #views added to the imports #sir said to import views and not the function directly

urlpatterns = [
    path('admin/', admin.site.urls),
    path('helloworld/', views.Helloworld, name='helloworld'),
    path('home/', views.home, name='home'),
    path('json/', views.json, name='json'),
    path('json_response/', views.json_response, name='json_response'),
    path('template_helloworld/', views.template_helloworld, name='template_helloworld'),
    path('hello/', views.hello, name='hello'), #sir said to use the same view function for both urls, it will render the same template with the same context data
]
