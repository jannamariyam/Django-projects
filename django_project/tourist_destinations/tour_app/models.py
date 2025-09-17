from django.db import models

class Destination(models.Model):

    place_name = models.CharField(max_length=200)
    weather = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    map_link = models.URLField()
    description = models.TextField()

    def __str__(self):
        return self.place_name

    def get_first_image_url(self):
        first_image = self.images.first()
        return first_image.image.url if first_image else None

class DestinationImage(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='destination/')


