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
        label='Username',
        widget=forms.TextInput(attrs={
            'placeholder': 'Username',
            'required': 'required',
            'class': 'form-control'
        })
    )

    first_name = forms.CharField(
        label='First Name',
        validators=[
            RegexValidator(
                regex=r'^[A-Za-z ]+$',
                message='First name must contain only letters and spaces.'
            )
        ],
        widget=forms.TextInput(attrs={
            'placeholder': 'First Name',
            'required': 'required',
            'class': 'form-control'
        })
    )

    last_name = forms.CharField(
        label='Last Name',
        validators=[
            RegexValidator(
                regex=r'^[A-Za-z ]+$',
                message='Last name must contain only letters and spaces.'
            )
        ],
        widget=forms.TextInput(attrs={
            'placeholder': 'Last Name',
            'required': 'required',
            'class': 'form-control'
        })
    )

    email = forms.EmailField(
        label='Email',
        validators=[
            EmailValidator(message='Enter a valid email address.')
        ],
        widget=forms.EmailInput(attrs={
            'placeholder': 'Email',
            'required': 'required',
            'class': 'form-control'
        })
    )

    password = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Password',
            'required': 'required',
            'class': 'form-control'
        })
    )

    confirm_password = forms.CharField(
        label='Confirm Password',
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Confirm Password',
            'required': 'required',
            'class': 'form-control'
        })
    )

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password']

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if len(username) < 4:
            raise ValidationError('Username must be at least 4 characters long.')

        if len(re.findall(r'[A-Za-z]', username)) < 2:
            raise ValidationError('Username must contain at least two letters.')

        if User.objects.filter(username=username).exists():
            raise ValidationError('Username already exists.')
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise ValidationError('Email is already in use.')
        return email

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
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")
        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', "Passwords do not match.")


# -------------------------------
# User Profile Form
# -------------------------------

class UserProfileForm(forms.ModelForm):
    contact_number = forms.CharField(
        label='Contact Number',
        validators=[
            RegexValidator(
                regex=r'^\d{10}$',
                message='Contact number must be exactly 10 digits.'
            )
        ],
        widget=forms.TextInput(attrs={
            'placeholder': 'Contact Number',
            'required': 'required',
            'class': 'form-control'
        })
    )

    profile_pic = forms.ImageField(
        label='Profile Picture',
        required=False,
        widget=forms.ClearableFileInput(attrs={
            'class': 'form-control-file'
        })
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
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Title',
                'class': 'form-control',
                'required': 'required'
            }),
            'content': forms.Textarea(attrs={
                'placeholder': 'Write your blog content here...',
                'class': 'form-control',
                'rows': 6,
                'required': 'required'
            }),
            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control-file'
            })
        }


# -------------------------------
# Comment Form
# -------------------------------

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'placeholder': 'Write a comment...',
                'class': 'form-control',
                'rows': 3,
                'required': 'required'
            })
        }