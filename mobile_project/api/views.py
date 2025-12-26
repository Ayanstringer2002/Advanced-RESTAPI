from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import status
from django.db.models import Avg, Case, When

from .models import Place, Review, User

# API ROOT
class ApiRootView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({
            "message": "API is working",
            "endpoints": {
                "token": "/api/token/",
                "register": "/api/register/",
                "add_review": "/api/review/",
                "search": "/api/search/"
            }
        })


# USER REGISTRATION
class RegisterView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username = request.data.get("username")
        password = request.data.get("password")
        phone_number = request.data.get("phone_number")

        if not username or not password or not phone_number:
            return Response(
                {"error": "username, password and phone_number are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if User.objects.filter(username=username).exists():
            return Response(
                {"error": "Username already exists"},
                status=status.HTTP_400_BAD_REQUEST
            )

        if User.objects.filter(phone_number=phone_number).exists():
            return Response(
                {"error": "Phone number already registered"},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = User.objects.create_user(
            username=username,
            password=password,
            phone_number=phone_number
        )

        return Response({
            "message": "User registered successfully",
            "user_id": user.id
        }, status=status.HTTP_201_CREATED)


# ADD / UPDATE REVIEW
class AddReviewView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        name = request.data.get("name")
        address = request.data.get("address")
        rating = request.data.get("rating")
        text = request.data.get("text", "")

        if not name or not address or rating is None:
            return Response(
                {"error": "name, address and rating are required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        place, _ = Place.objects.get_or_create(
            name=name,
            address=address
        )

        Review.objects.update_or_create(
            place=place,
            user=request.user,
            defaults={
                "rating": rating,
                "text": text
            }
        )

        return Response({"message": "Review added successfully"})



# SEARCH PLACES
class SearchView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        name = request.GET.get("name")
        min_rating = request.GET.get("min_rating")

        qs = Place.objects.annotate(
            average_rating=Avg("reviews__rating")
        )

        if min_rating:
            qs = qs.filter(average_rating__gte=float(min_rating))

        if name:
            qs = qs.filter(name__icontains=name).order_by(
                Case(
                    When(name__iexact=name, then=0),
                    default=1
                ),
                "name"
            )

        return Response([
            {
                "id": place.id,
                "name": place.name,
                "address": place.address,
                "average_rating": round(place.average_rating or 0, 2)
            }
            for place in qs
        ])
