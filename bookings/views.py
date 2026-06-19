from rest_framework.decorators import api_view
from bookings.serializers import BookingSerializer,BankAccountSerializer
from rest_framework.response import Response
from bookings.emails import send_booking_confirmation
from rest_framework import status
from bookings.models import BankAccount




@api_view(["POST"])
def create_booking(request):

    serializer = BookingSerializer(
        data=request.data
    )


    if serializer.is_valid():

        booking = serializer.save()
        send_booking_confirmation(booking)


        return Response(
            {
                "message": "Booking created successfully",
                "booking": BookingSerializer(booking).data
            },
            status=status.HTTP_201_CREATED
        )
    print(serializer.errors)

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

@api_view(["GET"])
def Get_BankAccount(request):
    account = BankAccount.objects.filter(
        is_active=True
    ).first()


    serializer = BankAccountSerializer(account)

    return Response(serializer.data)
    