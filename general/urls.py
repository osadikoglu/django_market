from django.urls import path
from django.contrib.auth import views as auth_views # Django'nun hazır auth view'larını çağırdık
from . import views

app_name = 'general'

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    
    # GİRİŞ YAPMA (Hazır View Kullanıyoruz)
    path('login/', auth_views.LoginView.as_view(template_name='general/login.html', authentication_form=None), name='login'),

    # ÇIKIŞ YAPMA (Bunun için view yazacağız, hazır olan bazen sorun çıkarabiliyor)
    path('logout/', views.logout_view, name='logout'),
]