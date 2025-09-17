from django import forms

class AdminLoginForm(forms.Form):
    username1 = forms.CharField(label='Username')
    password = forms.CharField(label='Password', widget=forms.PasswordInput)