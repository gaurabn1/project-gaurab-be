from rest_framework import serializers

from ward.models import Ward


class UpdateWardSerializer(serializers.ModelSerializer):
    is_active = serializers.BooleanField(required=False)  # add this

    class Meta:
        model = Ward
        fields = "__all__"

        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def update(self, instance, validated_data):
        print(
            f"[LS] -> serializers/ward/update.py:17 -> validated_data: {validated_data}\n"
        )
        is_active = validated_data.pop("is_active", None)

        instance = super().update(instance, validated_data)

        if is_active is not None:
            user = instance.user
            user.is_active = is_active
            user.save(update_fields=["is_active"])

        return instance
