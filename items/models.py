from django.db import models
from django.contrib.auth.models import User # İlanı kimin eklediğini bilmemiz için User modelini çağırdık

# 1. KATEGORİ MODELİ
class Category(models.Model):
    name = models.CharField(max_length=255) # Kategori adı (Örn: Elektronik)

    # Admin panelinde kategori isimleri "Category object (1)" yerine düzgün görünsün diye:
    class Meta:
        verbose_name_plural = 'Categories' # Çoğul ismini düzelttik
        
    def __str__(self):
        return self.name

# 2. ÜRÜN/İLAN MODELİ
class Item(models.Model):
    category = models.ForeignKey(Category, related_name='items', on_delete=models.CASCADE)
    # related_name='items': Kategori üzerinden ürünlere kolayca ulaşmamızı sağlar.
    # on_delete=models.CASCADE: Kategori silinirse, ona bağlı ürünler de silinsin.

    created_by = models.ForeignKey(User, related_name='items', on_delete=models.CASCADE)
    # İlanı oluşturan kullanıcı. Kullanıcı silinirse ilanları da silinsin.

    title = models.CharField(max_length=255) # Başlık
    description = models.TextField(blank=True, null=True) # Açıklama (Zorunlu değil)
    price = models.FloatField() # Fiyat
    image = models.ImageField(upload_to='item_images', blank=True, null=True) # Resim
    is_sold = models.BooleanField(default=False) # Satıldı mı?
    created_at = models.DateTimeField(auto_now_add=True) # Oluşturulma tarihi (Otomatik eklenir)
    
    def __str__(self):
        return self.title