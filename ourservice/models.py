from django.db import models

class Service(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    icon = models.CharField(max_length=100, blank=True)   # Optional icon class (Bootstrap/Icon library)
    read_more_link = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.title
class Guard(models.Model):
    name = models.CharField(max_length=150)
    position = models.CharField(max_length=120)  # Like "Head Guard", "Security Officer"
    experience_years = models.IntegerField()
    image = models.ImageField(upload_to="guards", null=True, blank=True)

    def __str__(self):
        return self.name
class About(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    image = models.ImageField(upload_to="about", null=True, blank=True)
    read_link = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.title
class Contact(models.Model):
    fullname = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.fullname
