from django.db import models
from django.utils.text import slugify

class Skill(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    icon = models.ImageField(upload_to='media/')
    level = models.IntegerField()
    category = models.CharField(max_length=100)
    description = models.TextField()
    experience_years = models.CharField(max_length=50)
    projects_count = models.CharField(max_length=50)
    key_features = models.CharField(max_length=100)
    use_cases = models.CharField(max_length=100)
    certifications = models.CharField(max_length=100)
    related_skills = models.CharField(max_length=100)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name
