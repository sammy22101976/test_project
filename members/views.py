from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Member

# Create your views here.

def members (request):
    record = Member.objects.all()
    return render (request, 'all_members.html', {'record': record})
  
def details (request, id):
    member = Member.objects.get(id=id)
    return render (request, 'details.html', {'member': member})

def myfirst (request):
    return render (request, 'myfirst.html')

def testing (request):
    template = loader.get_template('testing.html')
    context = {
        'fruit': ['apple', 'banana', 'cherry'],
    }
    return HttpResponse(template.render(context, request))