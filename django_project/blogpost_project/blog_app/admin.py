from django.contrib import admin
from django.urls import reverse, path
from django.utils.html import format_html
from django.http import HttpResponseRedirect
from .models import BlogPost, Comment, UserProfile

# BlogPost Admin - Add Delete Option
@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'created_at', 'updated_at', 'delete_post')
    list_filter = ('created_at', 'author')
    search_fields = ('title', 'content', 'author__username')
    ordering = ('-created_at',)
    date_hierarchy = 'created_at'

    # Add Delete button in list
    def delete_post(self, obj):
        delete_url = reverse('admin:%s_%s_delete' % (obj._meta.app_label, obj._meta.model_name), args=[obj.pk])
        return format_html('<a href="{}">Delete</a>', delete_url)
    delete_post.short_description = 'Delete'

# Comment Admin - Add Delete Option
@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'post', 'created_at')
    list_filter = ('created_at', 'author')
    search_fields = ('content', 'author__username')
    ordering = ('-created_at',)

# UserProfile Admin - Add Block/Unblock Option
@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'bio', 'view_user_details', 'block_unblock')
    search_fields = ('user__username',)

    # Actions to block/unblock users
    actions = ['block_users', 'unblock_users']

    @admin.action(description='Block selected users')
    def block_users(self, request, queryset):
        for profile in queryset:
            profile.user.is_active = False
            profile.user.save()

    @admin.action(description='Unblock selected users')
    def unblock_users(self, request, queryset):
        for profile in queryset:
            profile.user.is_active = True
            profile.user.save()

    def view_user_details(self, obj):
        return format_html('<a href="{}">View Details</a>', reverse('admin:auth_user_change', args=[obj.user.id]))
    view_user_details.short_description = 'User Details'

    def block_unblock(self, obj):
        if obj.user.is_active:
            return format_html('<a href="{}">Block</a>', reverse('admin:block_user', args=[obj.pk]))
        else:
            return format_html('<a href="{}">Unblock</a>', reverse('admin:unblock_user', args=[obj.pk]))
    block_unblock.short_description = 'Block/Unblock'

    # Add custom admin URLs
    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('block/<int:pk>/', self.admin_site.admin_view(self.block_user_view), name='block_user'),
            path('unblock/<int:pk>/', self.admin_site.admin_view(self.unblock_user_view), name='unblock_user'),
        ]
        return custom_urls + urls

    def block_user_view(self, request, pk):
        profile = UserProfile.objects.get(pk=pk)
        profile.user.is_active = False
        profile.user.save()
        self.message_user(request, f"User '{profile.user.username}' has been blocked.")
        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))

    def unblock_user_view(self, request, pk):
        profile = UserProfile.objects.get(pk=pk)
        profile.user.is_active = True
        profile.user.save()
        self.message_user(request, f"User '{profile.user.username}' has been unblocked.")
        return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
