from rest_framework import serializers
from .models import Booking, Price,BankAccount,Payment


class PriceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Price
        fields = [
            "id",
            "room_price",
        ]
class BankAccountSerializer(serializers.ModelSerializer):
    class Meta:
        model=BankAccount
        fields="__all__"

class BookingSerializer(serializers.ModelSerializer):

    price_detail = PriceSerializer(
        source="price",
        read_only=True
    )


    fullName = serializers.CharField(
        source="fullname"
    )

    checkIn = serializers.DateField(
        source="check_in"
    )

    checkOut = serializers.DateField(
        source="check_out"
    )

    days = serializers.CharField(
        source="number_of_days"
    )

    rooms = serializers.CharField(
        source="number_of_rooms"
    )

    guideRequired = serializers.BooleanField(
        source="tour_guide_required"
    )
    


    total = serializers.DecimalField(
        source="total_price",
        max_digits=10,
        decimal_places=2,
        read_only=True
    )
    payment_proof = serializers.ImageField(
        write_only=True
    )


    class Meta:
        model = Booking

        fields = [
            "fullName",
            "email",
            "phone",
            "checkIn",
            "checkOut",
            "rooms",
            "adults",
            "guideRequired",
            "days",
            "price",
            "price_detail",
            "total",
           
            "payment_proof"
        
        ]


    def create(self, validated_data):

        payment_proof = validated_data.pop("payment_proof")

        days = int(validated_data["number_of_days"])

        rooms = int(validated_data["number_of_rooms"])

        price = Price.objects.last()

        room_total = (
            price.room_price *
            days *
            rooms
        )

        total = room_total

        booking = Booking.objects.create(
            **validated_data,
            price=price,
            total_price=total
        )

        Payment.objects.create(
            booking=booking,
            payment_proof=payment_proof
        )

        return booking
class PaymentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Payment
        fields = "__all__"