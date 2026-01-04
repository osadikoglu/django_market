from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required # güvenlik kilidi için
from .models import Item, Category # Modelleri çağırdık
from .forms import NewItemForm, EditItemForm # items/forms.py dosyasındaki formumuzu çağırdık
from django.db.models import Q


# Create your views here.

def index(request):
    # Veritabanından satılmamış (is_sold=False) ilk 6 ürünü getir
    items = Item.objects.filter(is_sold=False)[0:6]

    # Tüm kategorileri getir
    categories = Category.objects.all()

    return render(request, 'items/index.html', {
        'items': items,
        'categories': categories
    })
def browse(request):
    query = request.GET.get('query', '') # Arama çubuğundan gelen kelimeyi al
    category_id = request.GET.get('category', 0) # Kategori seçildiyse ID'sini al
    categories = Category.objects.all()
    items = Item.objects.filter(is_sold=False) # Sadece satılmamışları getir

    if category_id:
        items = items.filter(category_id=category_id)

    if query:
        # Başlığında VEYA (Q | Q) açıklamasında aranan kelime geçenleri bul
        items = items.filter(Q(title__icontains=query) | Q(description__icontains=query))

    return render(request, 'items/browse.html', {
        'items': items,
        'query': query,
        'categories': categories,
        'category_id': int(category_id)
    })
def detail(request, pk):
    # veritabanına git, pk'si (id'si) eşleşen ürünü getir.
    # bulmazsan 404 hatası ver, site çökmesin.
    item = get_object_or_404(Item, pk=pk)

    #Bonus: Aynı kategorideki ürünleri de getir
    related_items = Item.objects.filter(category=item.category, is_sold=False).exclude(pk=pk)[0:3]

    return render(request, 'items/detail.html', {
        'item': item,
        'related_items': related_items
    })

@login_required
def new(request):
    if request.method == 'POST':
        # Formu ve yüklenen dosyaları (resimleri) al
        form = NewItemForm(request.POST, request.FILES)
        
        if form.is_valid():
            item = form.save(commit=False) # Bekle, hemen kaydetme
            item.created_by = request.user # "Bu ilanı şu kullanıcı ekledi" bilgisini ekle
            item.save() # Şimdi kaydet
            
            return redirect('items:detail', pk=item.id) # Ürün detayına git
    else:
        form = NewItemForm() # Boş form göster

    return render(request, 'items/form.html', {
        'form': form,
        'title': 'Yeni İlan Ekle',
    })

# items/views.py en alt satır

@login_required
def delete(request, pk):
    # Kritik Güvenlik Önlemi:
    # Sadece ID'si tutan ürünü değil, AYNI ZAMANDA sahibi (created_by) ben olan ürünü getir.
    # Eğer başkasının ürün ID'sini yazarlarsa 404 hatası alırlar.
    item = get_object_or_404(Item, pk=pk, created_by=request.user)
    
    item.delete() # Veritabanından sil
    
    return redirect('dashboard:index') # Silince Dashboard'a geri dön (redirect)

@login_required
def edit(request, pk):
    item = get_object_or_404(Item, pk=pk, created_by=request.user)

    if request.method == 'POST':
        # instance=item : "Bu form, veritabanındaki BU ürünün üzerine yazacak" demektir.
        form = EditItemForm(request.POST, request.FILES, instance=item) 
        
        if form.is_valid():
            form.save()
            return redirect('items:detail', pk=item.id)
    else:
        # GET isteği: Sayfa açıldığında formun içini mevcut bilgilerle doldur.
        form = EditItemForm(instance=item)

    return render(request, 'items/form.html', {
        'form': form,
        'title': 'İlanı Düzenle', # Kullanıcı başlığı "İlanı Düzenle" olarak görecek
    })