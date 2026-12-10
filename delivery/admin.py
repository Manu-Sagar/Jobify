from django.contrib import admin
from .models import User,JobNotification,SavedJob,AppliedJob
# Register your models here.
admin.site.register(User)
admin.site.register(JobNotification)
admin.site.register(SavedJob)
admin.site.register(AppliedJob)