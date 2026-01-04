from .models import ConversationMessage

def unread_count(request):
    if request.user.is_authenticated:
        # Kullanıcının dahil olduğu konuşmalarda, okunmamış ve kendisinin YAZMADIĞI mesajları say
        count = ConversationMessage.objects.filter(
            conversation__members__in=[request.user.id],
            is_read=False
        ).exclude(created_by=request.user).count()

        return {'unread_count': count}
    else:
        return {'unread_count': 0}