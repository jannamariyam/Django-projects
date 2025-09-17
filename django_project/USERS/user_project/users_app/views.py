from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from .models import Users, Admin
from .serializers import UserSerializer, AdminSerializer
from rest_framework.generics import RetrieveAPIView
from .serializers import UsersSerializer

# --- Admin create ---
class AdminCreateView(generics.CreateAPIView):
    queryset = Admin.objects.all()
    serializer_class = AdminSerializer
    permission_classes = [AllowAny]

# --- Admin login (no token, just checks credentials) ---
class AdminLoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        username1 = request.data.get("username1")
        password = request.data.get("password")
        if not username1 or not password:
            return Response({"error": "Username and password required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            admin = Admin.objects.get(username1=username1)
            if admin.check_password(password):
                return Response({"message": "Login successful"})
            else:
                return Response({"error": "Invalid password"}, status=status.HTTP_400_BAD_REQUEST)
        except Admin.DoesNotExist:
            return Response({"error": "Invalid username"}, status=status.HTTP_400_BAD_REQUEST)

# --- User create ---
class UsersCreateView(generics.CreateAPIView):
    queryset = Users.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]

# --- User list ---
class UsersListView(generics.ListAPIView):
    queryset = Users.objects.all()
    serializer_class = UserSerializer
    permission_classes = [AllowAny]

# --- User update ---
class UsersUpdateView(generics.RetrieveUpdateAPIView):
    queryset = Users.objects.all()
    serializer_class = UserSerializer
    lookup_field = 'id'
    permission_classes = [AllowAny]

# --- User delete ---
class UsersDeleteView(generics.RetrieveDestroyAPIView):
    queryset = Users.objects.all()
    serializer_class = UserSerializer
    lookup_field = 'id'
    permission_classes = [AllowAny]


class AdminUserDetailAPI(RetrieveAPIView):
    queryset = Users.objects.all()
    serializer_class = UsersSerializer