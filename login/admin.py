from django.contrib import admin
from .models import User, Employee, Task, Feedback, Vazhipaadu, Star, CreditCardPayment, Booking, Thozhuka, Kalabham

# Custom UserAdmin for custom User model
@admin.register(User)
class CustomUserAdmin(admin.ModelAdmin):
	list_display = ("fullname", "email", "phone", "is_staff", "date_joined")
	search_fields = ("fullname", "email", "phone")
	list_filter = ("is_staff", "date_joined")
	ordering = ("-date_joined",)

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
	list_display = ("fullname", "email", "phone", "status", "created_at")
	search_fields = ("fullname", "email", "phone", "status")
	list_filter = ("status", "created_at")

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
	list_display = ("title", "assigned_to", "due_date", "status", "created_at")
	search_fields = ("title", "assigned_to__fullname", "status")
	list_filter = ("status", "due_date", "created_at")

@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
	list_display = ("user", "feedback", "created_at", "reply")
	search_fields = ("user__fullname", "feedback")
	list_filter = ("created_at",)

@admin.register(Vazhipaadu)
class VazhipaaduAdmin(admin.ModelAdmin):
	list_display = ("name", "price", "created_at")
	search_fields = ("name",)
	list_filter = ("created_at",)

@admin.register(Star)
class StarAdmin(admin.ModelAdmin):
	list_display = ("name", "created_at")
	search_fields = ("name",)
	list_filter = ("created_at",)

@admin.register(CreditCardPayment)
class CreditCardPaymentAdmin(admin.ModelAdmin):
	list_display = ("user", "card_holder_name", "card_number_last4", "amount_paid", "status", "created_at")
	search_fields = ("user__fullname", "card_holder_name", "card_number_last4")
	list_filter = ("status", "created_at")

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
	list_display = ("user", "Vazhipaadu", "Star", "date", "quantity", "total_price")
	search_fields = ("user__fullname", "Vazhipaadu__name", "Star__name")
	list_filter = ("date",)

@admin.register(Thozhuka)
class ThozhukaAdmin(admin.ModelAdmin):
	list_display = ("user", "date", "time_slot")
	search_fields = ("user__fullname", "date", "time_slot")
	list_filter = ("date", "time_slot")

@admin.register(Kalabham)
class KalabhamAdmin(admin.ModelAdmin):
	list_display = ("name", "date")
	search_fields = ("name",)
	list_filter = ("date",)
