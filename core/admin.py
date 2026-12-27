from django.contrib import admin

from .models import (
    Enquiry, Faq, OrganizationType, Package, PackageItem, ProcessStep,
    Service, TeamRole,
)


@admin.register(OrganizationType)
class OrganizationTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'sort_order', 'is_active')
    list_editable = ('sort_order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name',)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'sort_order', 'is_active')
    list_editable = ('sort_order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')


class PackageItemInline(admin.TabularInline):
    model = PackageItem
    extra = 1
    fields = ('text', 'sort_order')


@admin.register(Package)
class PackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'featured', 'sort_order', 'is_active')
    list_editable = ('featured', 'sort_order', 'is_active')
    list_filter = ('is_active', 'featured')
    search_fields = ('name', 'description')
    inlines = [PackageItemInline]


@admin.register(PackageItem)
class PackageItemAdmin(admin.ModelAdmin):
    list_display = ('text', 'package', 'sort_order')
    list_editable = ('sort_order',)
    list_filter = ('package',)
    search_fields = ('text',)


@admin.register(TeamRole)
class TeamRoleAdmin(admin.ModelAdmin):
    list_display = ('title', 'sort_order', 'is_active')
    list_editable = ('sort_order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')


@admin.register(ProcessStep)
class ProcessStepAdmin(admin.ModelAdmin):
    list_display = ('title', 'sort_order', 'is_active')
    list_editable = ('sort_order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('title', 'description')


@admin.register(Faq)
class FaqAdmin(admin.ModelAdmin):
    list_display = ('question', 'sort_order', 'is_active')
    list_editable = ('sort_order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('question', 'answer')


@admin.register(Enquiry)
class EnquiryAdmin(admin.ModelAdmin):
    list_display = ('org', 'name', 'email', 'org_type', 'service', 'handled', 'created_at')
    list_filter = ('handled', 'org_type', 'created_at')
    search_fields = ('org', 'name', 'email', 'message')
    list_editable = ('handled',)
    readonly_fields = ('created_at',)
    date_hierarchy = 'created_at'
