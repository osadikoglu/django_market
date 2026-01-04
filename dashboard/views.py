from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from items.models import Item # items uygulamasındaki modeli çağırdık

@login_required # Sadece giriş yapanlar görebilir
def index(request):
    # Veritabanı Sorgusu: created_by = request.user (Sadece benimkiler)
    items = Item.objects.filter(created_by=request.user)

    return render(request, 'dashboard/index.html', {
        'items': items,
    })