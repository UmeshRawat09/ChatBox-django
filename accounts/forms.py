from django import forms
from .models import CustomUser

class SignUpForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={
        'class' : 'form-control w-100',
    }))

    class Meta:
        model = CustomUser
        fields = ['email', 'username', 'password']
        widgets = {
            'password': forms.PasswordInput(),
        }


    def __init__(self, *args, **kwargs):
        super(SignUpForm, self).__init__(*args, **kwargs)
        
        for field in self.fields:
            self.fields[field].widget.attrs['class'] = 'form-control w-100'