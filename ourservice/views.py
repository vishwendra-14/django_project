from django.shortcuts import render
from .models import Service, Guard, About

def home(request):
    services = Service.objects.all()
    guards = Guard.objects.all()
    about = About.objects.all()

    return render(request, "index.html", {
        "services": services,
        "guards": guards,
        "about": about,
    })
