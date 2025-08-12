from django.contrib import admin

# Register your models here.
from .models import user,Prompt,userprompt

admin.site.register(user)
admin.site.register(Prompt)
admin.site.register(userprompt)