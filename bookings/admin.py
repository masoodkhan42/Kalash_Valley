from django.contrib import admin
from .models import Booking,BankAccount,Payment,Price
# Register your models here.
# admin.site.register(Price)
# admin.site.register(Booking)
# admin.site.register(BankAccount)
# admin.site.register(Payment)
@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):

    list_display = (
        "fullname",
        "email",
        "phone",
        "check_in",
        "check_out",
        "number_of_rooms",
        "number_of_days",
        "tour_guide_required",
        "total_price",
    )


    list_filter = (
        "tour_guide_required",
        "check_in",
        "check_out",
    )


    search_fields = (
        "fullname",
        "email",
        "phone",
    )


    readonly_fields = (
        "total_price",
    )


    fieldsets = (

        (
            "Customer Information",
            {
                "fields": (
                    "fullname",
                    "email",
                    "phone",
                )
            }
        ),


        (
            "Booking Details",
            {
                "fields": (
                    "check_in",
                    "check_out",
                    "number_of_rooms",
                    "adults",
                    "number_of_days",
                    "tour_guide_required",
                )
            }
        ),


        (
            "Pricing",
            {
                "fields": (
                    "price",
                    "total_price",
                )
            }
        ),

    )
@admin.register(Price)
class PriceAdmin(admin.ModelAdmin):

    list_display = (
        "id",
        "room_price",
    )



@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):

    list_display = (
        "booking",
        "transaction_id",
        "created_at",
    )


    list_filter = (
        "created_at",
    )


    search_fields = (
        "booking__fullname",
        "transaction_id",
    )



@admin.register(BankAccount)
class BankAccountAdmin(admin.ModelAdmin):

    list_display = (
        "account_title",
        "bank_name",
        "account_number",
        "iban",
    )
