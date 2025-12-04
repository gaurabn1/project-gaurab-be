from rest_framework.generics import CreateAPIView
from rest_framework.response import Response
from rest_framework import status
from serializers.ward import CreateWardSerializer, RegisterWardSerializer

from ward.models import Ward


class CreateWardView(CreateAPIView):
    serializer_class = CreateWardSerializer
    queryset = Ward.objects.all()


class RegisterWardView(CreateAPIView):
    serializer_class = RegisterWardSerializer
    queryset = Ward.objects.all()

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        ward = serializer.save()

        return Response(CreateWardSerializer(ward).data, status=status.HTTP_201_CREATED)
