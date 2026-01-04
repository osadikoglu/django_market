from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from items.models import Item
from .models import Conversation
from .forms import ConversationMessageForm

@login_required
def new_conversation(request, item_pk):
    item = get_object_or_404(Item, pk=item_pk)

    # 1. KURAL: Kendine mesaj atamazsın
    if item.created_by == request.user:
        return redirect('dashboard:index')

    # 2. KURAL: Zaten konuşma var mı? Varsa oraya git.
    conversations = Conversation.objects.filter(item=item).filter(members__in=[request.user.id])
    
    if conversations:
        # Şimdilik ana sayfaya atıyoruz, birazdan burayı 'Inbox'a yönlendireceğiz.
        return redirect('dashboard:index') 

    if request.method == 'POST':
        form = ConversationMessageForm(request.POST)

        if form.is_valid():
            # Konuşmayı oluştur
            conversation = Conversation.objects.create(item=item)
            conversation.members.add(request.user) # Mesajı atan
            conversation.members.add(item.created_by) # İlan sahibi
            conversation.save()

            # Mesajı oluştur
            conversation_message = form.save(commit=False)
            conversation_message.conversation = conversation
            conversation_message.created_by = request.user
            conversation_message.save()

            return redirect('items:detail', pk=item_pk) # Mesaj gitti, ürün sayfasına dön
    else:
        form = ConversationMessageForm()
    
    return render(request, 'conversation/new.html', {
        'form': form
    })

@login_required
def inbox(request):
    # Kullanıcının üye olduğu konuşmaları getirir
    conversations = Conversation.objects.filter(members__in=[request.user.id])

    return render(request, 'conversation/inbox.html', {
        'conversations': conversations
    })

@login_required
def detail(request, pk):
    # İlgili konuşmayı çekiyoruz
    conversation = get_object_or_404(Conversation, pk=pk)

    # Güvenlik önlemi: Eğer kullanıcı bu konuşmanın üyesi değilse, panele geri at.
    # Başkasının mesajını URL'den numara değiştirip okuyamasın.
    if request.user not in conversation.members.all():
        return redirect('conversation:inbox')
    
    # --- BAŞLANGIÇ: YENİ EKLENECEK KISIM ---
    # Eğer mesajı ben yazmadıysam (karşıdan geldiyse), okundu (True) yap.
    for message in conversation.messages.all():
        if message.created_by != request.user:
            message.is_read = True
            message.save()
            
    # Eğer 'modified_at' alanını güncellemek istemiyorsan conversation.save() yapmana gerek yok.
    # --- BİTİŞ ---

    if request.method == 'POST':
        form = ConversationMessageForm(request.POST)

        if form.is_valid():
            conversation_message = form.save(commit=False)
            conversation_message.conversation = conversation
            conversation_message.created_by = request.user
            conversation_message.save()

            conversation.save() # Konuşmanın 'modified_at' tarihini güncelle

            return redirect('conversation:detail', pk=pk)
    else:
        form = ConversationMessageForm()

    return render(request, 'conversation/detail.html', {
        'conversation': conversation,
        'form': form
    })