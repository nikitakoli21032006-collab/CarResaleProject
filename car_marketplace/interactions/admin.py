from django.contrib import admin
from .models import Favourite, Inquiry, Review, Report

admin.site.register(Favourite)
admin.site.register(Inquiry)
admin.site.register(Review)
admin.site.register(Report)