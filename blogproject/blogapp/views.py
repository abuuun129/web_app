#from django.views.generic import ListView
from django.shortcuts import render
#from .models import BlogPost
from django.views.generic.base import TemplateView

#Create your views here.

#class IndexView(ListView):
#    template_name = 'index.html'

class IndexView(TemplateView):
    template_name = 'blogapp/index.html'

    #queryset = BlogPost.objects.order_by('-posted_at')

