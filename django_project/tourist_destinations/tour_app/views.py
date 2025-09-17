import requests
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from rest_framework import generics
from rest_framework.permissions import AllowAny
from .forms import DestinationForm
from .models import Destination, DestinationImage
from .serializers import DestinationSerializer
from django.core.paginator import Paginator

# --- REST API Views ---

class DestinationCreate(generics.ListCreateAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer
    permission_classes = [AllowAny]

class DestinationDetail(generics.RetrieveAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer

class DestinationUpdate(generics.RetrieveUpdateAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer

class DestinationDelete(generics.DestroyAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer

class DestinationSearchViewSet(generics.ListAPIView):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer

    def get_queryset(self):
        name = self.kwargs.get('query')
        return Destination.objects.filter(place_name__icontains=name)


# --- Web Views ---

# Create a new destination
def create_destination(request):
    if request.method == 'POST':
        form = DestinationForm(request.POST)
        if form.is_valid():
            try:
                destination = form.save()
                images = request.FILES.getlist('images')
                if len(images) > 6:
                    messages.error(request, "You can upload up to 6 images.")
                    return render(request, 'create_destination.html', {'form': form})

                for image in images:
                    DestinationImage.objects.create(destination=destination, image=image)

                messages.success(request, "Destination created successfully.")
                return redirect('index')
            except Exception as e:
                messages.error(request, f"Error while saving: {str(e)}")
        else:
            messages.error(request, "Form is not valid.")
    else:
        form = DestinationForm()

    return render(request, 'create_destination.html', {'form': form})


# Fetch destination details
def destination_fetch(request, id):
    api_url = f'http://127.0.0.1:8000/detail/{id}'
    response = requests.get(api_url)
    if response.status_code == 200:
        data = response.json()
        details = data['description'].split('.')
        destination_obj = Destination.objects.get(id=id)
        images = DestinationImage.objects.filter(destination=destination_obj)

        return render(request, 'destination_fetch.html', {
            'destinations': data,
            'details': details,
            'images': images
        })

    return render(request, 'destination_fetch.html')


# Update a destination
def update_detail(request, id):
    destination = get_object_or_404(Destination, id=id)

    if request.method == 'POST':
        form = DestinationForm(request.POST, instance=destination)
        if form.is_valid():
            try:
                form.save()

                # Delete selected existing images
                delete_image_ids = request.POST.getlist('delete_images')
                if delete_image_ids:
                    DestinationImage.objects.filter(id__in=delete_image_ids, destination=destination).delete()

                # Add new images (max 6 total)
                new_images = request.FILES.getlist('images')
                existing_count = DestinationImage.objects.filter(destination=destination).count()

                if existing_count + len(new_images) > 6:
                    messages.error(request, f"You can only have up to 6 images per destination. Currently: {existing_count}")
                    return render(request, 'destination_update.html', {
                        'form': form,
                        'destinations': destination
                    })

                for image in new_images:
                    DestinationImage.objects.create(destination=destination, image=image)

                messages.success(request, "Destination updated successfully.")
                return redirect('destination_fetch', id=destination.id)
            except Exception as e:
                messages.error(request, f"Error updating destination: {str(e)}")
        else:
            messages.error(request, "Form is not valid.")
    else:
        form = DestinationForm(instance=destination)

    return render(request, 'destination_update.html', {
        'form': form,
        'destinations': destination
    })


# Delete destination
def destination_delete(request, id):
    destination = get_object_or_404(Destination, pk=id)
    if request.method == 'POST':
        destination.delete()
        return redirect('index')
    return render(request, 'destination_confirm_delete.html', {'destination': destination})


# Homepage / index
def index(request):
    search_query = request.POST.get('search', '')
    if search_query:
        destinations = Destination.objects.filter(place_name__icontains=search_query)
    else:
        destinations = Destination.objects.all()

    # Attach first image URL for display
    for dest in destinations:
        first_image = dest.images.first()
        dest.get_first_image_url = first_image.image.url if first_image else None

    paginator = Paginator(destinations, 6)  # Paginate 6 per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'index.html', {
        'destinations': page_obj
    })
