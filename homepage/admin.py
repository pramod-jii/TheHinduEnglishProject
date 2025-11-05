from django.contrib import admin
from .models import User, G_book, Admin, Admin_manage_event, DailyPractice, Donation

# Register your models here.


admin.site.register(User)
admin.site.register(G_book)
admin.site.register(Admin)
admin.site.register(Admin_manage_event)
admin.site.register(DailyPractice)
admin.site.register(Donation)