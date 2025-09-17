from rest_framework import serializers
from .models import Users, Admin

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = '__all__'

class AdminSerializer(serializers.ModelSerializer):
    con_password = serializers.CharField(write_only=True)

    class Meta:
        model = Admin
        fields = ['id', 'admin_name', 'mail', 'username1', 'password', 'con_password']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, data):
        if data['password'] != data['con_password']:
            raise serializers.ValidationError("Passwords do not match.")
        return data

    def create(self, validated_data):
        validated_data.pop('con_password')
        admin = Admin(
            admin_name=validated_data['admin_name'],
            mail=validated_data['mail'],
            username1=validated_data['username1'],
        )
        admin.set_password(validated_data['password'])
        admin.save()
        return admin


class UsersSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = '__all__'