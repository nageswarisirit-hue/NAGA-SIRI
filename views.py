from django.contrib import messages
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST
from .models import SiteProfile, Skill, Education, Project, Certificate, SocialLink, ContactMessage

def home(request):
    context = {
        "profile": SiteProfile.objects.first(),
        "skills": Skill.objects.all(),
        "education_list": Education.objects.all(),
        "projects": Project.objects.all(),
        "certificates": Certificate.objects.all(),
        "social_links": SocialLink.objects.all(),
    }
    return render(request, "portfolio/home.html", context)

@require_POST
def contact(request):
    name = request.POST.get("name", "").strip()
    email = request.POST.get("email", "").strip()
    subject = request.POST.get("subject", "").strip()
    message = request.POST.get("message", "").strip()
    if not all([name, email, subject, message]):
        messages.error(request, "Please complete every field.")
    else:
        ContactMessage.objects.create(name=name, email=email, subject=subject, message=message)
        messages.success(request, "Thank you! Your message has been saved.")
    return redirect("home")
