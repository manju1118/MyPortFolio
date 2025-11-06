from django.db import models
from django.urls import reverse


from django.utils.text import slugify


class Service(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('siteapp:service_detail', kwargs={'slug': self.slug})

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Project(models.Model):
    title = models.CharField(max_length=150)
    summary = models.TextField(blank=True)
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    url = models.URLField(blank=True)
    slug = models.SlugField(unique=True)
    services = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='projects', blank=True, null=True)  # <-- added
    created_at = models.DateTimeField(auto_now_add=True, blank=True, null=True )

    def get_absolute_url(self):
        return reverse('siteapp:project_detail', kwargs={'slug': self.slug})

    def __str__(self):
        return self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.email}"
