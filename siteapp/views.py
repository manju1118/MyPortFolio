from django.shortcuts import render, redirect, get_object_or_404
from .models import Project, Service
from .forms import ContactForm
from django.contrib import messages



def home(request):
    
    services = list(Service.objects.all())

    # Split services into chunks of 3
    chunked_services = [services[i:i+3] for i in range(0, len(services), 3)]
    service_slug = request.GET.get('service')
    if service_slug:
        selected = get_object_or_404(Service, slug=service_slug)
        projects = selected.projects.all()
    else:
        projects = Project.objects.all()
        selected = None
    form = ContactForm(request.POST or None)
    # rest same ...
    return render(request, 'siteapp/home.html', {'projects':projects, 'services':services, 'form':form, 'selected':selected,'chunked_services': chunked_services})


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    return render(request, 'siteapp/service_detail.html', {'project': project})

def service_detail(request, slug):
    service = get_object_or_404(Service, slug=slug)
    projects = Project.objects.filter(service=service) 
    return render(request, 'siteapp/service_detail.html', {'service': service, 'projects': projects})