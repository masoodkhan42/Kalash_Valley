from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import ContactSerializer
from contact.email import send_contact_email

@api_view(["POST"])
def contact_view(request):

    serializer = ContactSerializer(
        data=request.data
    )

    serializer.is_valid(
        raise_exception=True
    )
    contact=serializer.save()  # noqa: F841
        
        
    

    data = serializer.validated_data
        # Send email here
    send_contact_email(data)

    return Response({
        "message": "Contact form submitted successfully"
    })

