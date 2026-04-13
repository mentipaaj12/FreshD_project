from django.shortcuts import render
from django.http import HttpResponse
from .models import Student

def home(request, name):
    # return HttpResponse("Home Page")
    return render(request, 'home.html', {'name': name})

def about(request):
    # return HttpResponse("About Page")
    return render(request, 'about.html')

def menu(request):
    return render(request, 'menu.html')

def contact(request):
    # return HttpResponse("Contact Page")
    return render(request, 'contact.html')

def user(request, name):
    return HttpResponse(f"welcome {name}")

def product(request, id):
    return HttpResponse(f"request ID: {id}")

def orders(request, order_id, executive):
    if order_id>5:
        time = (order_id*5)//2
    else:
        time = ((order_id+5)*5)//2    
    return HttpResponse(f"ORDER with orderID: {order_id} WAS DELIVERED SUCCESSFULLY BY {executive} in bolt speed of {time}min")

def product12(request):
    category = request.GET.get('category1')
    return HttpResponse(f"categories are these:{category}")


def testing(request, marks):
    return render(request, 'testing.html', {'marks': marks, 'name': 'ramu', 'students': ['raman', 'shantulu','jasmine', 'shyamu', 'shankar']})

def students(request):
    students= Student.objects.all()
    # students = Student.objects.filter(marks__gte=50)
    #doubleeeee underscoreeeeeeeeeeee yaaaar111111111111
    # Student.objects.filter(name='ramu')
    # Student.objects.filter(name__contains='ra')
    # Student.objects.filter(name__contains='ra')
    # Student.objects.get(id=1) 
    # returns fetches single object error if not found and if multiple finds 
    
    return render(request, 'student.html', {'students': students})

def toppers(request):
    students = Student.objects.filter(marks__gte=50)
    return render(request, 'toppers.html', { 'students': students})

