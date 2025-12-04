from rest_framework.generics import DestroyAPIView

from ward.models import Ward


class DestroyWardView(DestroyAPIView):
    queryset = Ward.objects.all()

    def perform_destroy(self, instance):
        user = instance.user
        super().perform_destroy(instance)  # deletes the Ward
        user.delete()  # deletes the associated User
