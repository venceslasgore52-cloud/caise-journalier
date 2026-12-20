from rest_framework.serializers import ModelSerializer

from .models import User, Profile, SocialAccount


class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

    def create(self, validated_data):
        return User.objects.create(**validated_data)


class ProfileSerializer(ModelSerializer):
    class Meta:
        model = Profile
        fields = '__all__'

    def create(self, validated_data):
        return Profile.objects.create(**validated_data)


class SocialAccountSerializer(ModelSerializer):
    class Meta:
        model = SocialAccount
        fields = '__all__'

    def create(self, validated_data):
        return SocialAccount.objects.create(**validated_data)