from django.shortcuts import render, get_object_or_404
from core.models import Profile
from .models import Project


def project_list(request):
    return render(request, "projects/list.html", {
        "profile": Profile.objects.first(),
        "projects": Project.objects.all(),
    })


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    others = Project.objects.exclude(pk=project.pk)[:3]
    return render(request, "projects/detail.html", {
        "profile": Profile.objects.first(),
        "project": project,
        "others": others,
    })