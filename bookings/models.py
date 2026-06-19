from django.db import models

# Create your models here.

class Price(models.Model):
    room_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )
 

class Booking(models.Model):

    ROOM_CHOICES = {
    "1": "1 Room",
    "2": "2 Rooms",
    "3": "3 Rooms",
    "4": "4 Rooms",
    }
    ADULTS_CHOICES={
        "1":"1 Adult",
        "2":"2 Adults",
        "3":"3 Adults",
        "4":"4 Adults",
    }
    NUMBER_OF_DAYS={
        "1":"1 Day",
        "2":"2 Days",
        "3":"3 Days",
        "4":"4 Days"
    }
    fullname=models.CharField()
    email=models.EmailField()
    phone=models.TextField()
    check_in=models.DateField()
    check_out=models.DateField()
    number_of_rooms = models.CharField(
        max_length=1,
        choices=ROOM_CHOICES.items()
    )
    adults=models.CharField(
        max_length=1,
        choices=ADULTS_CHOICES.items()
    )
    tour_guide_required=models.BooleanField(default=False)
    number_of_days=models.CharField(max_length=1,choices=NUMBER_OF_DAYS.items())
    


    price = models.ForeignKey(
        Price,
        on_delete=models.CASCADE,
        related_name="bookings",
        null=True
    )


    total_price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=0
    )

    def __str__(self):
        return self.fullname



class Payment(models.Model):



    booking = models.OneToOneField(
        Booking,
        on_delete=models.CASCADE
    )


    transaction_id = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )


    payment_proof = models.ImageField(
        upload_to="payment_receipts/"
    )


    


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return f"{self.booking} Payment"

class BankAccount(models.Model):

    account_title = models.CharField(
        max_length=100
    )

    bank_name = models.CharField(
        max_length=100
    )

    account_number = models.CharField(
        max_length=50
    )

    iban = models.CharField(
        max_length=50
    )
    is_active = models.BooleanField(
        default=False
    )

    def __str__(self):
        return self.bank_name





