from django.db import models
from django.utils.text import slugify


class Project(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True, help_text="Khali chhor dein, khud ban jayega")
    short_description = models.TextField(max_length=300, help_text="Card par dikhne wali chhoti description")
    full_description = models.TextField(help_text="Detail page ki poori description")
    features = models.TextField(blank=True, help_text="Har feature naye line par likhein")
    technologies = models.CharField(max_length=300, help_text="Comma se alag karein: Django, PostgreSQL, Bootstrap")
    thumbnail = models.ImageField(upload_to="projects/thumbnails/", blank=True, null=True)
    live_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def tech_list(self):
        return [t.strip() for t in self.technologies.split(",") if t.strip()]

    def feature_list(self):
        return [f.strip() for f in self.features.splitlines() if f.strip()]

    def __str__(self):
        return self.title


class ProjectImage(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="projects/screenshots/")
    caption = models.CharField(max_length=150, blank=True)

    def __str__(self):
        return f"{self.project.title} - screenshot"