from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.models import User
from django.http import HttpResponseForbidden

from .forms import UserRegisterForm, UserProfileForm, BlogPostForm, CommentForm
from .models import BlogPost, Comment, UserProfile

# -------------------------
# Role Selection Landing Page
# -------------------------
def select_role(request):
    return render(request, 'select_role.html')

@staff_member_required
def admin_redirect(request):
    return redirect('/admin/')

@login_required
def user_redirect(request):
    if request.user.is_staff:
        return redirect('admin_redirect')  # Staff goes to admin
    else:
        return redirect('landing_page')    # Normal user goes to landing page

def landing_page(request):
    return render(request, 'landing.html')

# -------------------------
# Home Page with Pagination and Search
# -------------------------
@login_required
def home(request):
    query = request.GET.get('q', '').strip()
    posts_list = BlogPost.objects.all().order_by('-created_at')

    if query:
        posts_list = posts_list.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )

        users_list = User.objects.filter(username__icontains=query)
        if users_list:
            posts_list = posts_list.filter(author__in=users_list)

    paginator = Paginator(posts_list, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'home.html', {
        'page_obj': page_obj,
        'query': query
    })

# -------------------------
# Search View
# -------------------------
@login_required
def search_view(request):
    query = request.GET.get('q', '').strip()
    message = None
    posts_list = BlogPost.objects.none()
    users_list = User.objects.none()
    user_profiles = []

    if query:
        posts_list = BlogPost.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query)
        )
        users_list = User.objects.filter(username__icontains=query)

        for user in users_list:
            try:
                user_profiles.append(UserProfile.objects.get(user=user))
            except UserProfile.DoesNotExist:
                pass

        if not posts_list and not users_list:
            message = "No posts or users found matching your query."

    return render(request, 'search_results.html', {
        'posts_list': posts_list,
        'users_list': users_list,
        'user_profiles': user_profiles,
        'query': query,
        'message': message
    })

# -------------------------
# Register
# -------------------------


def register(request):
    if request.method == 'POST':
        user_form = UserRegisterForm(request.POST)
        profile_form = UserProfileForm(request.POST, request.FILES)

        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user.password)
            user.save()

            try:
                profile = UserProfile.objects.get(user=user)
                profile_form = UserProfileForm(request.POST, request.FILES, instance=profile)
                messages.info(request, 'Your profile has been updated.')
            except UserProfile.DoesNotExist:
                profile = profile_form.save(commit=False)
                profile.user = user
                if 'profile_pic' in request.FILES:
                    profile.profile_pic = request.FILES['profile_pic']
                else:
                    profile.profile_pic = 'default/profile.png'  # <-- Put your actual default pic here
                profile.save()
                messages.success(request, 'Registration successful. Please log in.')

            return redirect('login')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        user_form = UserRegisterForm()
        profile_form = UserProfileForm()

    return render(request, 'register.html', {
        'user_form': user_form,
        'profile_form': profile_form
    })

# -------------------------
# Profile Views
# -------------------------
@login_required
def view_profile(request):
    profile = get_object_or_404(UserProfile, user=request.user)

    # Ensure profile_pic is set to a default if not provided
    if not profile.profile_pic:
        profile.profile_pic = 'profile_pics/default.jpg'

    return render(request, 'view_profile.html', {'profile': profile})

@login_required
def view_user_profile(request, username):
    user = get_object_or_404(User, username=username)
    profile = get_object_or_404(UserProfile, user=user)
    is_own_profile = request.user == user

    # Ensure profile_pic is set to a default if not provided
    if not profile.profile_pic:
        profile.profile_pic = 'profile_pics/default.jpg'

    return render(request, 'view_user_profile.html', {
        'profile': profile,
        'is_own_profile': is_own_profile
    })

@login_required
def edit_profile(request):
    profile = get_object_or_404(UserProfile, user=request.user)
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated successfully!")
            return redirect('view_profile')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = UserProfileForm(instance=profile)

    return render(request, 'edit_profile.html', {'profile_form': form})

# -------------------------
# Blog Post Views
# -------------------------
@login_required
def create_post(request):
    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, "Post created successfully!")
            return redirect('home')
    else:
        form = BlogPostForm()
    return render(request, 'create_post.html', {'form': form})

def view_posts(request):
    posts_list = BlogPost.objects.all().order_by('-created_at')
    paginator = Paginator(posts_list, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'view_posts.html', {
        'page_obj': page_obj,
        'posts_list': posts_list
    })

@login_required
def post_detail(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)
    comments = post.comments.all()
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.author = request.user
            comment.post = post
            comment.save()
            messages.success(request, "Comment added.")
            return redirect('post_detail', post_id=post.id)
    else:
        form = CommentForm()

    return render(request, 'post_detail.html', {
        'post': post,
        'comments': comments,
        'comment_form': form
    })

@login_required
def edit_post(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)
    if post.author != request.user:
        return HttpResponseForbidden("You are not allowed to edit this post.")

    if request.method == 'POST':
        form = BlogPostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Post updated successfully.")
            return redirect('post_detail', post_id=post.id)
    else:
        form = BlogPostForm(instance=post)

    return render(request, 'edit_post.html', {'form': form, 'post': post})

@login_required
def delete_post(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)
    if post.author == request.user:
        post.delete()
        messages.success(request, "Post deleted successfully.")
    else:
        messages.error(request, "You are not allowed to delete this post.")
    return redirect('home')

# -------------------------
# Comment Views
# -------------------------
@login_required
def add_comment(request, post_id):
    post = get_object_or_404(BlogPost, id=post_id)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.author = request.user
            comment.post = post
            comment.save()
            messages.success(request, "Comment added.")
    return redirect('post_detail', post_id=post.id)

@login_required
def edit_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    if comment.author != request.user:
        return HttpResponseForbidden("You are not allowed to edit this comment.")

    if request.method == 'POST':
        form = CommentForm(request.POST, instance=comment)
        if form.is_valid():
            form.save()
            messages.success(request, "Comment updated.")
            return redirect('post_detail', post_id=comment.post.id)
    else:
        form = CommentForm(instance=comment)

    return render(request, 'edit_comment.html', {'form': form, 'comment': comment})

@login_required
def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    if comment.author != request.user:
        return HttpResponseForbidden("You are not allowed to delete this comment.")

    if request.method == 'POST':
        post_id = comment.post.id
        comment.delete()
        messages.success(request, "Comment deleted.")
        return redirect('post_detail', post_id=post_id)

    return render(request, 'confirm_delete.html', {'object': comment, 'type': 'comment'})

# -------------------------
# Add Bio
# -------------------------
@login_required
def add_bio(request):
    profile = request.user.profile
    if request.method == 'POST':
        bio = request.POST.get('bio')
        word_count = len(bio.split())
        if word_count > 30:
            error_message = f"Bio cannot exceed 30 words. You have {word_count} words."
            return render(request, 'add_bio.html', {'error_message': error_message, 'bio': profile.bio})

        profile.bio = bio
        profile.save()
        messages.success(request, "Your bio has been updated successfully!")
        return redirect('home')

    return render(request, 'add_bio.html', {'bio': profile.bio})

# -------------------------
# Custom Login View
# -------------------------
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if user.is_staff:
                return redirect('admin_redirect')  # Staff users go to admin
            else:
                return redirect('landing_page')    # Normal users go to landing page
        else:
            messages.error(request, "Invalid username or password.")
    return render(request, 'registration/login.html')
@login_required
def user_redirect(request):
    return redirect('landing_page')  # Always go to landing page, no staff check here
@staff_member_required
def admin_redirect(request):
    return redirect('/admin/')