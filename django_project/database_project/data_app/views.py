from django.shortcuts import render

from .models import my_Table

def Table_show(request):
    table = my_Table.objects.all()
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        table = my_Table(name=name, email=email)
        table.save()
    return render(request, 'table.html', {'table': table})