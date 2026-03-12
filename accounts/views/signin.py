from accounts.views.base import Base
from accounts.auth import Authentication
from accounts.serializers import UserSerializer

from rest_framework.response import Response
from rest_framework_simplejwt.tokens import RefreshToken
class SignIn(Base):
    def post(self, request):
        # Aceita dados do body (JSON/form) ou da query string
        data = request.data if request.data else request.query_params
        email = data.get("email")
        password = data.get("password")

        user = Authentication.signin(self, email=email, password=password)

        enterprise = self.get_enterprise_user(user.id)

        token = RefreshToken.for_user(user)

        serializer = UserSerializer(user)

        return Response({
            "user": serializer.data,
            "enterprise": enterprise,
            "refresh": str(token),
            "access": str(token.access_token),
        })
        