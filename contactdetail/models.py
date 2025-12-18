from django.db import models

class ContactForm(models.Model):
    name = models.CharField(max_length=150, blank=True, null=True)
    email = models.EmailField(max_length=150, blank=True, null=True)
    subject = models.CharField(max_length=150, blank=True, null=True)
    message = models.TextField(max_length=250, blank=True, null=True)
