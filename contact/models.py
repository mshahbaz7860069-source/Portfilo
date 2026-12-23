from django.db import models


class ContactMessage(models.Model):
    PROJECT_TYPES = [
        ("business", "Business Website"),
        ("ecommerce", "E-commerce Website"),
        ("webapp", "Custom Django Web App"),
        ("api", "REST API Development"),
        ("maintenance", "Website Maintenance"),
        ("other", "Other"),
    ]
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    project_type = models.CharField(max_length=20, choices=PROJECT_TYPES)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} - {self.subject}"