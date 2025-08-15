from django.shortcuts import render, get_object_or_404, redirect
from accounts.models import CustomUser
from message.models import Message
from django.db.models import Q
from django.contrib.auth.decorators import login_required

# Create your views here.

@login_required
def message(request, userid):
    users = CustomUser.objects.filter(is_superuser=False)

    
    receiver_name = get_object_or_404(CustomUser, id=userid)
    messages = Message.objects.filter(
        Q(sender_name=request.user, receiver_name=receiver_name) |
        Q(sender_name=receiver_name, receiver_name=request.user)
    ).order_by('time')
    

    if request.method == 'POST':
        message_text = request.POST.get('message')
        if message_text.strip():
            Message.objects.create(
                sender_name = request.user,
                receiver_name = receiver_name,
                text = message_text.strip(),
            )
        return redirect('message', userid=userid)

    context = {
        'users' : users,
        'receiver_name' : receiver_name,
        'messages' : messages,
    }
    return render(request, 'message/imbox.html', context)