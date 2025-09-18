from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator, EmailValidator
from .models import UserProfile, BlogPost, Comment
import re

# -------------------------------
# User Registration Form
# -------------------------------

class UserRegisterForm(forms.ModelForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'required': 'required'}),
        label='Username'
    )

    first_name = forms.CharField(
        widget=forms.TextInput(attrs={'required': 'required'}),
        label='First Name',
        validators=[
            RegexValidator(
                regex=r'^[A-Za-z ]+$',
                message='First name must contain only letters and spaces.'
            )
        ]
    )

    last_name = forms.CharField(
        widget=forms.TextInput(attrs={'required': 'required'}),
        label='Last Name',
        validators=[
            RegexValidator(
                regex=r'^[A-Za-z ]+$',
                message='Last name must contain only letters and spaces.'
            )
        ]
    )

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'required': 'required'}),
        label='Email',
        validators=[
            EmailValidator(message='Enter a valid email address.')
        ]
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'required': 'required'}),
        label='Password'
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'required': 'required'}),
        label='Confirm Password'
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password']

    def clean_username(self):
        username = self.cleaned_data.get('username')

        if len(username) < 4:
            raise ValidationError('Username must be at least 4 characters long.')

        letter_count = len(re.findall(r'[A-Za-z]', username))

        if letter_count < 2:
            raise ValidationError('Username must contain at least two letters.')

        return username

    def clean_password(self):
        password = self.cleaned_data.get('password')

        if len(password) < 6:
            raise ValidationError("Password must be at least 6 characters long.")
        if not re.search(r'[A-Z]', password):
            raise ValidationError("Password must contain at least one uppercase letter.")
        if not re.search(r'[a-z]', password):
            raise ValidationError("Password must contain at least one lowercase letter.")
        if not re.search(r'\d|\W', password):
            raise ValidationError("Password must contain at least one number or special character.")
        return password

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('password')
        confirm = cleaned_data.get('confirm_password')

        if password and confirm and password != confirm:
            self.add_error('confirm_password', "Passwords do not match.")

# -------------------------------
# User Profile Form
# -------------------------------

class UserProfileForm(forms.ModelForm):
    contact_number = forms.CharField(
        widget=forms.TextInput(attrs={'required': 'required'}),
        label='Contact Number',
        validators=[
            RegexValidator(
                regex=r'^\d{10}$',
                message='Contact number must be exactly 10 digits.'
            )
        ]
    )

    class Meta:
        model = UserProfile
        fields = ['profile_pic', 'contact_number']

# -------------------------------
# Blog Post Form
# -------------------------------

class BlogPostForm(forms.ModelForm):
    class Meta:
        model = BlogPost
        fields = ['title', 'content', 'image']

# -------------------------------
# Comment Form
# -------------------------------

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']