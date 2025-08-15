from django.shortcuts import render, redirect
from django.views import View
from django.contrib import auth
from django.contrib.auth.decorators import login_required
from .models import CustomUser
from .forms import SignUpForm
from django.db.models import Q



class SignUp(View):
    def get(self, request):
        form = SignUpForm()
        data = {
            'form' : form
        }
        return render(request, 'accounts/sign_up.html', data)
    
    def post(self, request):
        form = SignUpForm(request.POST)
        if form.is_valid():
            email = request.POST['email']
            name = request.POST['name']
            username = request.POST['username']
            password = request.POST['password']
            print(email,name,username,password)
            
            name_parts = name.split()
            first_name = name_parts[0]
            last_name = name_parts[-1]
            print(email,first_name,last_name,username,password)

            user = CustomUser.objects.create_user(email=email, first_name=first_name, last_name=last_name, username=username, password=password)
            user.save()
            return redirect('login')
        else:
            return redirect('signup')

class Login(View):
    def get(self, request):
        return render(request, 'accounts/login.html')
    
    def post(self, request):
        email = request.POST['email']
        password = request.POST['password']
        
        user = auth.authenticate(request, email=email, password=password)
        print(user)

        if user is not None:
            auth.login(request, user)
            return redirect('home')
        else:
            return redirect('login')


@login_required
def logout(request):
    auth.logout(request)
    return redirect('login')



class Search(View):
    def get(self, request):
        name = request.GET.get('name')
        if name:
            users = CustomUser.objects.filter(Q(first_name__icontains=name) | Q(last_name__icontains=name) | Q(username__icontains=name) | Q(email__icontains=name))

        context = {
            'users' : users
        }
        return render(request, 'home.html', context)