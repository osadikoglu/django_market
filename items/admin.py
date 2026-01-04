from django.contrib import admin
from .models import Category, Item 
# .models demek: "Benimle aynı klasördeki models dosyasından" demektir.

admin.site.register(Category)
admin.site.register(Item)