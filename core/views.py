from django.shortcuts import render
from .models import Profile, Skill, Service, Experience, Testimonial
from projects.models import Project
from contact.forms import ContactForm


def home(request):
    profile = Profile.objects.first()
    context = {
        "profile": profile,
        "frontend_skills": Skill.objects.filter(category="frontend"),
        "backend_skills": Skill.objects.filter(category="backend"),
        "database_skills": Skill.objects.filter(category="database"),
        "tools_skills": Skill.objects.filter(category="tools"),
        "total_skills": Skill.objects.count(),
        "services": Service.objects.all(),
        "work": Experience.objects.filter(entry_type="work"),
        "education": Experience.objects.filter(entry_type="education"),
        "testimonials": Testimonial.objects.all(),
        "featured_projects": Project.objects.filter(is_featured=True)[:3],
        "form": ContactForm(),
    }
    return render(request, "home.html", context)

def custom_404(request, exception):
    return render(request, "404.html", {"profile": Profile.objects.first()}, status=404)