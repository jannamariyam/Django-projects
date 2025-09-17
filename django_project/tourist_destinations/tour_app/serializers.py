from rest_framework import serializers
from .models import Destination, DestinationImage

class DestinationSerializer(serializers.ModelSerializer):
    Destination_img1 = serializers.ImageField(required=False, write_only=True)
    Destination_img2 = serializers.ImageField(required=False, write_only=True)
    Destination_img3 = serializers.ImageField(required=False, write_only=True)
    Destination_img4 = serializers.ImageField(required=False, write_only=True)
    Destination_img5 = serializers.ImageField(required=False, write_only=True)
    Destination_img6 = serializers.ImageField(required=False, write_only=True)

    class Meta:
        model = Destination
        fields = [
            'place_name', 'weather', 'state', 'district', 'map_link', 'description',
            'Destination_img1', 'Destination_img2', 'Destination_img3', 'Destination_img4', 'Destination_img5', 'Destination_img6'
        ]

    def create(self, validated_data):
        img1 = validated_data.pop('Destination_img1', None)
        img2 = validated_data.pop('Destination_img2', None)
        img3 = validated_data.pop('Destination_img3', None)
        img4 = validated_data.pop('Destination_img4', None)
        img5 = validated_data.pop('Destination_img5', None)
        img6 = validated_data.pop('Destination_img6', None)

        destination = Destination.objects.create(**validated_data)

        for img in [img1, img2, img3, img4,img5,img6]:
            if img:
                DestinationImage.objects.create(destination=destination, image=img)

        return destination
