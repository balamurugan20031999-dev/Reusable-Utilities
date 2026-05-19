from rest_framework.views import APIView
from rest_framework import status
from django.shortcuts import render
from django.views import View
from django.contrib.auth import authenticate

from reusableUtilities.utilities.validators import validate_email, validate_password
from reusableUtilities.utilities.responses import success_response
from reusableUtilities.utilities.exception import APIException

class LoginPageView(View):
    def get(self, request):
        return render(request, "login.html")


class LoginAPIView(APIView):
    """
    Example API demonstrating shared utilities usage.
    Accepts JSON: { "email": "", "password": "" }
    """
    def post(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        # Input validation (reusable)
        validate_email(email)
        validate_password(password)

        # Authenticate user (username = email here)
        user = authenticate(
            request,
            username=email,
            password=password
        )

        if not user:
            raise APIException(
                message="Invalid credentials",
                status_code=status.HTTP_401_UNAUTHORIZED
            )


        return success_response(
            data={"email": email},
            message="Login successful",
            status_code=status.HTTP_200_OK,
        )
