from django.db import models

# --------------------------
# Project Model
# --------------------------
class Project(models.Model):
    image = models.ImageField(upload_to='IMAGES/', blank=True, null=True)
    title = models.CharField(max_length=200)
    description = models.TextField()
    link = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# --------------------------
# Skill Model
# --------------------------
class Skill(models.Model):
    name = models.CharField(max_length=100)
    level = models.IntegerField(default=80)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.level}%)"

# --------------------------
# Contact Model
# --------------------------
class Contact(models.Model):
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    email = models.EmailField()
    github = models.URLField()
    linkedin = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.email

# --------------------------
# ContactMe Model
# --------------------------
class ContactMe(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()

    def __str__(self):
        return self.email
