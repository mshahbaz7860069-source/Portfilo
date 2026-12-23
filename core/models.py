from django.db import models


class Profile(models.Model):
    """Aapki main profile. Sirf ek hi entry honi chahiye."""
    full_name = models.CharField(max_length=100)
    title = models.CharField(max_length=150, default="Full Stack Web Developer")
    short_intro = models.TextField(help_text="Hero section ki chhoti description")
    about_text = models.TextField(help_text="About Me section ka content")
    profile_image = models.ImageField(upload_to="profile/", blank=True, null=True)
    logo = models.ImageField(upload_to="profile/", blank=True, null=True)
    cv_file = models.FileField(upload_to="cv/", blank=True, null=True, help_text="PDF upload karein")

    email = models.EmailField()
    whatsapp = models.CharField(max_length=30, help_text="Country code ke saath, jaise 923001234567")
    linkedin_url = models.URLField(blank=True, default="https://linkedin.com/in/your-profile")
    github_url = models.URLField(blank=True)

    years_experience = models.PositiveIntegerField(default=1)
    projects_completed = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"


class Skill(models.Model):
    CATEGORY_CHOICES = [
        ("frontend", "Frontend"),
        ("backend", "Backend"),
        ("database", "Database"),
        ("tools", "Tools"),
    ]
    name = models.CharField(max_length=50)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    percentage = models.PositiveIntegerField(default=80, help_text="0 se 100 tak")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["category", "order"]

    def __str__(self):
        return f"{self.name} ({self.get_category_display()})"


class Service(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, default="bi-code-slash",
                            help_text="Bootstrap Icons ka class naam, jaise bi-code-slash")
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.title


class Experience(models.Model):
    TYPE_CHOICES = [
        ("work", "Work Experience"),
        ("education", "Education"),
    ]
    entry_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    title = models.CharField(max_length=150, help_text="Job title ya degree")
    organization = models.CharField(max_length=150, help_text="Company ya university")
    start_date = models.CharField(max_length=30, help_text="Jaise: Jan 2023")
    end_date = models.CharField(max_length=30, default="Present")
    description = models.TextField(blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["entry_type", "order"]

    def __str__(self):
        return f"{self.title} - {self.organization}"


class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100, blank=True)
    message = models.TextField()
    photo = models.ImageField(upload_to="testimonials/", blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]

    def __str__(self):
        return self.name