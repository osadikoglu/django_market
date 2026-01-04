from django.contrib.auth.models import User
from django.db import models
from items.models import Item # items uygulamasındaki modeliçağırdık


class Conversation(models.Model):
    item = models.ForeignKey(Item, related_name='conversations', on_delete=models.CASCADE)
    members = models.ManyToManyField(User, related_name='conversations')
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True) # son mesaj tarihine göre otomatik sıralama

    class Meta:
        ordering = ['-modified_at',] #en yeni konuşma en üstte

    def __str__(self):
        return f"{self.item.title} için konuşma"

class ConversationMessage(models.Model):
    conversation = models.ForeignKey(Conversation, related_name='messages', on_delete=models.CASCADE)
    content = models.TextField()
    created_by = models.ForeignKey(User, related_name='created_messages', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    def __str__(self):
        return self.created_by.username



# Create your models here.
