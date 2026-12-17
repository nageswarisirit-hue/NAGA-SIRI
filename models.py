from django.db import models

class SiteProfile(models.Model):
    full_name = models.CharField(max_length=120, default="Your Name")
    headline = models.CharField(max_length=180, default="Aspiring Software Developer")
    short_intro = models.TextField(blank=True, default="Welcome to my personal portfolio.")
    about = models.TextField(blank=True)
    profile_picture = models.ImageField(upload_to="profile/", blank=True, null=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=120, blank=True)
    resume = models.FileField(upload_to="resume/", blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Site profile"
        verbose_name_plural = "Site profile"

    def __str__(self):
        return self.full_name

class Skill(models.Model):
    name = models.CharField(max_length=80)
    level = models.PositiveSmallIntegerField(default=75, help_text="Enter a value from 0 to 100.")
    category = models.CharField(max_length=80, blank=True, help_text="Example: Programming, Web, Tools")
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name

class Education(models.Model):
    institution = models.CharField(max_length=180)
    qualification = models.CharField(max_length=160)
    period = models.CharField(max_length=80, blank=True, help_text="Example: 2024 - 2028")
    description = models.TextField(blank=True)
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "-id"]

    def __str__(self):
        return f"{self.qualification} - {self.institution}"

class Project(models.Model):
    title = models.CharField(max_length=150)
    summary = models.TextField()
    image = models.ImageField(upload_to="projects/", blank=True, null=True)
    technologies = models.CharField(max_length=250, blank=True, help_text="Separate technologies with commas.")
    project_url = models.URLField(blank=True)
    source_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-featured", "-created_at"]

    def __str__(self):
        return self.title

class Certificate(models.Model):
    title = models.CharField(max_length=160)
    issuer = models.CharField(max_length=150, blank=True)
    issued_on = models.CharField(max_length=50, blank=True)
    image = models.ImageField(upload_to="certificates/", blank=True, null=True)
    credential_url = models.URLField(blank=True)

    class Meta:
        ordering = ["-id"]

    def __str__(self):
        return self.title

class SocialLink(models.Model):
    platform = models.CharField(max_length=60)
    url = models.URLField()
    icon_class = models.CharField(max_length=80, blank=True, help_text="Optional Bootstrap icon class, e.g. bi bi-linkedin")
    sort_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["sort_order", "platform"]

    def __str__(self):
        return self.platform

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=180)
    message = models.TextField()
    submitted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-submitted_at"]

    def __str__(self):
        return f"{self.name} - {self.subject}"
