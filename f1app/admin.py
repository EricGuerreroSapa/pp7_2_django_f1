from django.contrib import admin

# Register your models here.

from .models import Escuderia, Piloto

admin.site.register(Escuderia)
admin.site.register(Piloto)

