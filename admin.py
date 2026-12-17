from django.contrib import admin
from .models import SiteProfile, Skill, Education, Project, Certificate, SocialLink, ContactMessage

admin.site.site_header = "Personal Portfolio Administration"
admin.site.site_title = "Portfolio Admin"
admin.site.index_title = "Manage your portfolio content"

@admin.register(SiteProfile)
class SiteProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "headline", "email", "updated_at")
    fieldsets = (
        ("Personal information", {"fields": ("full_name", "headline", "short_intro", "about", "profile_picture")}),
        ("Contact details", {"fields": ("email", "phone", "location")}),
        ("Resume", {"fields": ("resume",)}),
    )

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "level", "sort_order")
    list_editable = ("level", "sort_order")
    list_filter = ("category",)
    search_fields = ("name", "category")

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ("qualification", "institution", "period", "sort_order")
    search_fields = ("institution", "qualification")

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "featured", "created_at")
    list_filter = ("featured",)
    search_fields = ("title", "summary", "technologies")

@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ("title", "issuer", "issued_on")
    search_fields = ("title", "issuer")

@admin.register(SocialLink)
class SocialLinkAdmin(admin.ModelAdmin):
    list_display = ("platform", "url", "sort_order")
    list_editable = ("sort_order",)

@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("name", "email", "subject", "submitted_at")
    search_fields = ("name", "email", "subject")
    readonly_fields = ("name", "email", "subject", "message", "submitted_at")
