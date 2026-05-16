from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Department,Orthology,Cardiology,Pathology,Pediatric
admin.site.register(Department)
admin.site.register(Orthology)
admin.site.register(Cardiology)
admin.site.register(Pathology)
admin.site.register(Pediatric)

