from django.contrib import admin
from .models import Supplier,Product,Delivery,Task
for model in (Supplier,Product,Delivery,Task): admin.site.register(model)
