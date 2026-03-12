from accounts.views.base import Base
from accounts.auth import Authentication
from accounts.serializers import UserSerializer

from rest_framework.response import Response
from rest_framework.permissions import AllowAny

class SignUp(Base):
    authentication_classes = ()
    permission_classes = [AllowAny]

    def post(self, request) -> None:
        # Aceita dados do body (JSON/form) ou da query string
        data = request.data if request.data else request.query_params
        email = data.get("email")
        password = data.get("password")
        name = data.get("name")

        auth = Authentication()
        user = auth.signup(name=name, email=email, password=password)

        serializer = UserSerializer(user)

        return Response({
            "user": serializer.data,
        })



