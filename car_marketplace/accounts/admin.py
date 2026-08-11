from django.contrib import admin
from .models import SellerProfile, BuyerProfile

admin.site.register(SellerProfile)
admin.site.register(BuyerProfile)