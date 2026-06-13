from django.db import models

class studentdetails(models.Model):
    s_id = models.IntegerField()
    Name = models.CharField(max_length=100)
    Qualification = models.CharField(max_length=100)
    Email = models.EmailField(max_length=100)
    Ph_no = models.CharField(max_length=15)
    Course = models.CharField(max_length=100)
    Status = models.CharField(max_length=15)
def __str__(self):
        return self.name
 