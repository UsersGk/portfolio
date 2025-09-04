from django.contrib import admin
from .models import Project, Skill, Contact, ContactMe  # Make sure ContactMe is imported

# --------------------------
# Project Admin
# --------------------------
@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'link', 'created_at')  # columns to show
    search_fields = ('title', 'description')        # search bar
    list_filter = ('created_at',)                   # filter sidebar
    ordering = ('-created_at',)                     # newest first

# --------------------------
# Skill Admin
# --------------------------
@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'level', 'created_at')
    search_fields = ('name',)
    list_filter = ('level',)
    ordering = ('name',)

# --------------------------
# Contact Admin
# --------------------------
@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('email', 'github', 'linkedin')
    search_fields = ('email', 'github', 'linkedin')

# --------------------------
# ContactMe Admin
# --------------------------
@admin.register(ContactMe)
class ContactMeAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'message')
    search_fields = ('name', 'email', 'message')
