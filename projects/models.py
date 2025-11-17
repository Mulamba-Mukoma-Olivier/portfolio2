from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.URLField()
    technologies = models.JSONField(default=list)
    features = models.JSONField(default=list)
    github_url = models.URLField(blank=True)
    demo_url = models.URLField(blank=True)
    status = models.CharField(max_length=50)
    full_description = models.TextField(blank=True)
    challenges = models.JSONField(default=list)
    learnings = models.JSONField(default=list)

    def __str__(self):
        return self.title
