from rest_framework.generics import UpdateAPIView
from serializers.ward import UpdateWardSerializer

from ward.models import Ward


class UpdateWardView(UpdateAPIView):
    serializer_class = UpdateWardSerializer
    queryset = Ward.objects.all()

    def update(self, request, *args, **kwargs):
        kwargs["partial"] = True
        return super().update(request, *args, **kwargs)
