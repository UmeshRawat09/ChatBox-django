from django.db import models
from accounts.models import CustomUser
# Create your models here.


class Message(models.Model):
    sender_name = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='sender_name')
    receiver_name = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='receiver_name')
    text = models.TextField()
    time =  models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.sender_name} -> {self.receiver_name}'
    