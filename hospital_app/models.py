from django.db import models

# Create your models here.
from django.db import models
# create parent class
class Department(models.Model):
    name = models.CharField(max_length=50)
    description = models.TextField()

    def __str__(self):
        return self.name
class Orthology(Department):
    ortho_hod=models.CharField(max_length=50)
class Cardiology(Department):
    cardio_hod=models.CharField(max_length=50)
class Pathology(Department):
    path_hod=models.CharField(max_length=50)
class Pediatric(Department):
    pedia_hod=models.CharField(max_length=50)
