from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.safestring import mark_safe
from .models import Referral, StaffOnDuty, Medicine, Prescription

admin.site.site_header = "Django administration"
admin.site.site_title = "Django site admin"
admin.site.index_title = "Site administration"

# ===== USERS - ADD ACTIONS (This fixes your empty Action dropdown) =====
def make_active(modeladmin, request, queryset):
    queryset.update(is_active=True)
    modeladmin.message_user(request, f"{queryset.count()} user(s) ACTIVATED ✅")
make_active.short_description = "✅ Activate selected users"

def make_inactive(modeladmin, request, queryset):
    queryset.update(is_active=False)
    modeladmin.message_user(request, f"{queryset.count()} user(s) DEACTIVATED ❌")
make_inactive.short_description = "❌ Deactivate selected users"

def make_staff(modeladmin, request, queryset):
    queryset.update(is_staff=True)
    modeladmin.message_user(request, f"{queryset.count()} user(s) made STAFF ⭐")
make_staff.short_description = "⭐ Make selected users Staff (can login to admin)"

def make_superuser(modeladmin, request, queryset):
    queryset.update(is_superuser=True, is_staff=True)
    modeladmin.message_user(request, f"{queryset.count()} user(s) made SUPERUSER 👑")
make_superuser.short_description = "👑 Make selected users Superuser"

class CustomUserAdmin(BaseUserAdmin):
    actions = [make_active, make_inactive, make_staff, make_superuser]
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active', 'date_joined')
    list_filter = ('is_staff', 'is_active', 'is_superuser')

try:
    admin.site.unregister(User)
except:
    pass
admin.site.register(User, CustomUserAdmin)

@admin.register(Referral)
class ReferralAdmin(admin.ModelAdmin):
    list_display = ('referral_code', 'patient_name', 'community', 'age', 'serious_badge', 'status', 'status_badge', 'follow_up_done', 'created_at')
    list_filter = ('status', 'is_serious', 'follow_up_done', 'community')
    search_fields = ('patient_name', 'phone', 'community', 'referral_code', 'symptoms')
    list_editable = ('status', 'follow_up_done')
    readonly_fields = ('created_at',)
    list_per_page = 20

    # ===== ACTIONS FOR REFERRAL =====
    actions = ['mark_completed', 'mark_referred', 'mark_rejected', 'mark_serious', 'mark_not_serious', 'mark_followup_done']

    def mark_completed(self, request, queryset):
        queryset.update(status='Completed')
        self.message_user(request, f"{queryset.count()} referral(s) marked COMPLETED ✅")
    mark_completed.short_description = "✅ Mark as Completed"

    def mark_referred(self, request, queryset):
        queryset.update(status='Referred')
        self.message_user(request, f"{queryset.count()} referral(s) marked REFERRED ⏳")
    mark_referred.short_description = "⏳ Mark as Referred"

    def mark_rejected(self, request, queryset):
        queryset.update(status='Rejected')
        self.message_user(request, f"{queryset.count()} referral(s) marked REJECTED ❌")
    mark_rejected.short_description = "❌ Mark as Rejected"

    def mark_serious(self, request, queryset):
        queryset.update(is_serious=True)
        self.message_user(request, f"{queryset.count()} referral(s) marked SERIOUS 🚨")
    mark_serious.short_description = "🚨 Mark as SERIOUS"

    def mark_not_serious(self, request, queryset):
        queryset.update(is_serious=False)
        self.message_user(request, f"{queryset.count()} referral(s) marked NOT SERIOUS")
    mark_not_serious.short_description = "🙂 Mark as NOT Serious"

    def mark_followup_done(self, request, queryset):
        queryset.update(follow_up_done=True)
        self.message_user(request, f"{queryset.count()} referral(s) follow-up DONE ✅")
    mark_followup_done.short_description = "✅ Mark Follow-up Done"

    def serious_badge(self, obj):
        if obj.is_serious:
            return mark_safe('<span style="background:#dc2626;color:#fff;padding:4px 10px;border-radius:20px;font-weight:800;font-size:12px;">🚨 SERIOUS</span>')
        return mark_safe('<span style="background:#f1f5f9;color:#333;padding:4px 10px;border-radius:20px;font-size:12px;">Normal</span>')
    serious_badge.short_description = "Serious"

    def status_badge(self, obj):
        if obj.status == 'Completed':
            return mark_safe('<span style="background:#16a34a;color:#fff;padding:4px 10px;border-radius:20px;font-weight:800;font-size:12px;">✅ Completed</span>')
        elif obj.status == 'Rejected':
            return mark_safe('<span style="background:#dc2626;color:#fff;padding:4px 10px;border-radius:20px;font-weight:800;font-size:12px;">❌ Rejected</span>')
        else:
            return mark_safe('<span style="background:#f59e0b;color:#fff;padding:4px 10px;border-radius:20px;font-weight:800;font-size:12px;">⏳ Referred</span>')
    status_badge.short_description = "Status"

    fieldsets = (
        ('👤 Patient Info', {
            'fields': ('patient_name', 'phone', 'age', 'community')
        }),
        ('🤒 Medical Info', {
            'fields': ('symptoms', 'prescription', 'is_serious')
        }),
        ('🏥 Referral Info', {
            'fields': ('referral_code', 'status', 'feedback', 'follow_up_done', 'created_at')
        }),
    )

@admin.register(StaffOnDuty)
class StaffOnDutyAdmin(admin.ModelAdmin):
    list_display = ('name', 'role_badge', 'phone', 'shift', 'is_on_duty', 'created_at')
    list_filter = ('role', 'is_on_duty')
    search_fields = ('name', 'phone')
    list_editable = ('is_on_duty',)

    # ===== ACTIONS FOR STAFF =====
    actions = ['mark_on_duty', 'mark_off_duty']

    def mark_on_duty(self, request, queryset):
        queryset.update(is_on_duty=True)
        self.message_user(request, f"{queryset.count()} staff marked ON DUTY 🟢")
    mark_on_duty.short_description = "🟢 Mark as ON Duty"

    def mark_off_duty(self, request, queryset):
        queryset.update(is_on_duty=False)
        self.message_user(request, f"{queryset.count()} staff marked OFF DUTY 🔴")
    mark_off_duty.short_description = "🔴 Mark as OFF Duty"

    def role_badge(self, obj):
        if obj.role == 'Doctor':
            return mark_safe('<span style="background:#2563eb;color:#fff;padding:4px 10px;border-radius:20px;font-weight:800;font-size:12px;">👨🏾‍⚕️ Doctor</span>')
        elif obj.role == 'Nurse':
            return mark_safe('<span style="background:#ec4899;color:#fff;padding:4px 10px;border-radius:20px;font-weight:800;font-size:12px;">👩🏾‍⚕️ Nurse</span>')
        else:
            return mark_safe('<span style="background:#0f766e;color:#fff;padding:4px 10px;border-radius:20px;font-weight:800;font-size:12px;">' + str(obj.role) + '</span>')
    role_badge.short_description = "Role"

@admin.register(Medicine)
class MedicineAdmin(admin.ModelAdmin):
    list_display = ('name', 'dosage', 'for_disease', 'stock', 'stock_badge', 'price', 'created_at')
    list_filter = ('for_disease',)
    search_fields = ('name', 'for_disease')
    list_editable = ('stock', 'price')

    # ===== ACTIONS FOR MEDICINE =====
    actions = ['mark_out_of_stock', 'restock_100']

    def mark_out_of_stock(self, request, queryset):
        queryset.update(stock=0)
        self.message_user(request, f"{queryset.count()} medicine(s) marked OUT OF STOCK ❌")
    mark_out_of_stock.short_description = "❌ Mark as OUT OF STOCK"

    def restock_100(self, request, queryset):
        queryset.update(stock=100)
        self.message_user(request, f"{queryset.count()} medicine(s) restocked to 100 💊")
    restock_100.short_description = "💊 Restock to 100"

    def stock_badge(self, obj):
        if obj.stock == 0:
            return mark_safe('<span style="background:#dc2626;color:#fff;padding:4px 10px;border-radius:20px;font-weight:800;font-size:12px;">❌ OUT OF STOCK</span>')
        elif obj.stock < 10:
            return mark_safe('<span style="background:#f59e0b;color:#fff;padding:4px 10px;border-radius:20px;font-weight:800;font-size:12px;">⚠️ Low: ' + str(obj.stock) + '</span>')
        else:
            return mark_safe('<span style="background:#16a34a;color:#fff;padding:4px 10px;border-radius:20px;font-weight:800;font-size:12px;">💊 ' + str(obj.stock) + ' in stock</span>')
    stock_badge.short_description = "Stock"

@admin.register(Prescription)
class PrescriptionAdmin(admin.ModelAdmin):
    list_display = ('referral', 'medicine', 'dosage_instructions', 'prescribed_by', 'created_at')
    search_fields = ('referral__patient_name', 'medicine__name')
    list_filter = ('prescribed_by',)