from django import forms
from . models import Student
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class StudentForm(forms.ModelForm):
    class Meta:
        model=Student
        fields=['firstname','lastname','age','course']
        widgets={
            'firstname':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter a name'}),
            'lastname':forms.TextInput(attrs={'class':'form-control'}),
            'age':forms.NumberInput(attrs={'class':'form-control'}),
            'course':forms.Select(choices=[
                                ('MIT','MIT'),
                                ('Cybersecurity','Cybersecurity'),
                                ('Data Science','Data Science'),
                                ('Artificial Intelligence','Artificial Intelligence'),
                            ],attrs={'class':'form-control'}
                            )
        }
class RegisterForm(UserCreationForm):
    class Meta:
        model=User
        fields=['username','email','password1','password2']
        widgets={
            'username':forms.TextInput(attrs={'class':'form-control','placeholder':'Enter a username'}),
            'email':forms.EmailInput(attrs={'class':'form-control'}),
            'password1':forms.PasswordInput(attrs={'class':'form-control'}),
            'password2':forms.PasswordInput(attrs={'class':'form-control'}),
        }