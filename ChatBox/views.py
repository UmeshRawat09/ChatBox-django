from django.shortcuts import render
from accounts.models import CustomUser
from django.contrib.auth.decorators import login_required


@login_required
def home(request):
    users = CustomUser.objects.filter(is_superuser=False)
    superuser = CustomUser.objects.filter(is_superuser=True)
    context = {
        'users' : users,
        'superuser' : superuser
    }
    return render(request, 'home.html', context)