from django.shortcuts import render, redirect
from .models import Project, Skill, Contact, ContactMe

def home(request):
    projects = Project.objects.all()
    skills = Skill.objects.all()
    contact = Contact.objects.first()
    return render(request, "myapp/home.html", {"projects": projects, "skills": skills, "contact": contact})

def about(request):
    return render(request, "myapp/about.html")

def projects(request):
    projects = Project.objects.all()
    for project in projects:
        print(f"Project: {project.title}, Image URL: {project.image.url if project.image else 'No image'}")
    return render(request, "myapp/projects.html", {"projects": projects})

def skills(request):
    skills = Skill.objects.all()
    return render(request, "myapp/skills.html", {"skills": skills})

def contact(request):
    return render(request, "myapp/contact.html")

def submit_contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        ContactMe.objects.create(name=name, email=email, message=message)
        return redirect('home')
