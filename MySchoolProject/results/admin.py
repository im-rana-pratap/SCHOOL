from django.contrib import admin
from .models import Student, Mark, ClassLevel, SessionYear

admin.site.register(ClassLevel)
admin.site.register(SessionYear) # Isse admin se saal add kar payenge
admin.site.register(Student)
admin.site.register(Mark)