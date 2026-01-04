from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm # Django'nun hazır üyelik formu
from django.contrib.auth import logout # <-- 'logout' burada olmalı
def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save() # Kullanıcıyı veritabanına kaydet
            return redirect('general:login') # Başarılıysa giriş sayfasına gönder
    else:
        form = UserCreationForm() # Sayfa ilk açıldığında boş form göster

    return render(request, 'general/signup.html', {
        'form': form
    })
def logout_view(request):
    logout(request)
    return redirect('/')