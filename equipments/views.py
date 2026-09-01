from django.http import HttpResponse, HttpResponseRedirect
from django.template import loader
from django.urls import reverse
from .models import Equipment

def equipments(request):
    myequipments = Equipment.objects.all().values()
    context = {
        'myequipments': myequipments
    }
    template = loader.get_template('all_equipments.html')
    return HttpResponse(template.render(context, request))

def details(request, id):
    myequipment = Equipment.objects.get(id=id)
    template = loader.get_template('details_2.html')
    context = {
        'myequipment': myequipment
    }
    return HttpResponse(template.render(context, request))

def main(request):
    template = loader.get_template("main_2.html")
    return HttpResponse(template.render())

def add(request):
    template = loader.get_template('add_2.html')
    return HttpResponse(template.render({}, request))

def addrecord(request):
    x = request.POST['first']
    y = request.POST['number']
    z = request.POST['date']
    equipment = Equipment(name=x, register_number=y, register_date=z)
    equipment.save()
    return HttpResponseRedirect(reverse('equipments'))

def delete(request, id):
    equipment = Equipment.objects.get(id=id)
    equipment.delete()
    return HttpResponseRedirect(reverse('equipments'))

def update(request, id):
    myequipment = Equipment.objects.get(id=id)
    template = loader.get_template('update_2.html')
    context = {
        'myequipment': myequipment,
    }
    return HttpResponse(template.render(context, request))

def updaterecord(request, id):
    first = request.POST['first']
    number = request.POST['number']
    date = request.POST['date']
    equipment = Equipment.objects.get(id=id)
    equipment.name = first
    equipment.register_number = number
    equipment.register_date = date
    equipment.save()
    return HttpResponseRedirect(reverse('equipments'))
