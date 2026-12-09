from django.contrib import admin
from .models import Users, Phonenumber


admin.site.register([Users, Phonenumber])
# Register your models here.
