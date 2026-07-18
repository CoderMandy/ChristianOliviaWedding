from django.db import models

# Create your models here.
class Guest(models.Model):
  first_name = models.CharField(max_length=30)
  last_name = models.CharField(max_length=30)
  email = models.EmailField()
  is_attending = models.BooleanField(default=True)
  number_of_guests = models.PositiveBigIntegerField(default=1)
  created_at = models.DateTimeField(auto_now_add=True)
  
  def __str__(self):
    return f"{self.first_name} {self.last_name} ({'Attending' if self.is_attending else 'Not attending'})"