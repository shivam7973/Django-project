from django.db import models
from django.contrib.auth.models import User

class Register2(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=20)
    last_name = models.CharField(max_length=20)   # ✅ fixed
    gender = models.CharField(max_length=10)
    date_of_birth = models.DateField()
    email = models.EmailField()
    place= models.CharField(max_length=20,null=True,blank=True)

    def __str__(self):
        return self.first_name


class Contact(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    reply = models.TextField(blank=True, null=True)
    is_seen = models.BooleanField(default=False)

    def _str_(self):
        return self.name

    