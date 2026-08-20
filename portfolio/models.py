from django.db import models

# Create your models here.


class ContactMessages(models.Model):
    email = models.EmailField()
    subject = models.CharField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.email:<30} ----- {self.subject:<20}"
