from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from blog_app.forms import UserRegisterForm, UserProfileForm, BlogPostForm
from blog_app.models import BlogPost

# New: Initial landing page (does NOT require login)
def landing_page(request):
    return render(request, 'landing.html')  # Template to be created

# Home page (after login)
@login_required(login_url='login')
def home(request):
    posts = BlogPost.objects.all().order_by('-created_at')
    return render(request, 'home.html', {
        'user': request.user,
        'posts': posts
    })

# Registration
def register(request):
    if request.method == 'POST':
        user_form = UserRegisterForm(request.POST)
        profile_form = UserProfileForm(request.POST, request.FILES)

        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save()
            user.set_password(user.password)
            user.save()
            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            return redirect('landing')
    else:
        user_form = UserRegisterForm()
        profile_form = UserProfileForm()

    return render(request, 'register.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })

# Update profile
@login_required(login_url='login')
def update_profile(request):
    if request.method == 'POST':
        profile_form = UserProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if profile_form.is_valid():
            profile_form.save()
            return redirect('home')  # Redirect after saving the profile
    else:
        profile_form = UserProfileForm(instance=request.user.profile)

    return render(request, 'update_profile.html', {'profile_form': profile_form})

# Create blog post
@login_required(login_url='login')
def create_post(request):
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('home')
    else:
        form = BlogPostForm()
    return render(request, 'create_post.html', {'form': form})

# View all posts
def view_posts(request):
    posts = BlogPost.objects.all().order_by('-created_at')
    return render(request, 'view_posts.html', {'posts': posts})
def search_view(request):
    return render(request, 'search_results.html')