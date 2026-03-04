from django.shortcuts import render, redirect
from .models import *
from django.contrib import messages

def home(request):
    return render(request,'base.html')
# Create your views here.

def list_user(request):
    customers= Customer.objects.all().order_by("-zip_code")
    context={'customers':customers}
    return render(request,"utilisateur/list_user.html",context)


def add_user(request):
    print(request)

    if request.method == "POST":
        data={
            'name':request.POST.get('Name'),
            'addresse' : request.POST.get('Addresse'),
            'phone' : request.POST.get('Phone'),
            'sex' : request.POST.get('Sexe'),
            'age' : request.POST.get('Age'),
            'zip_code' : request.POST.get('Zip_code'),
            'save_by' : request.user
        }
     
        try:
            print(data)
            new_customer = Customer.objects.create(**data)

            if new_customer:
                messages.success(request,"ajout effectue avec succes")
                print('ajoute effectuer')
                return redirect ("list-user")
            
            messages.error(request,"erreur lors de l'ajout")
            print('error de l\'ajout')
            return render(request,"utilisateur/add_user.html")

        except Exception as e:

            messages.error(request,f"desole votre syste a detecter une erreur{e}")
            print(f'erreur exception{e}')
            return render(request,"utilisateur/add_user.html")
    else :
        return render(request,"utilisateur/add_user.html")
    
    
def list_invoices(request):
    invoices = Invoice.objects.all().order_by("-add_invoices_date")
    context = {
        'invoices':invoices
    }
    return render(request,"utilisateur/list_invoices.html",context)


def add_invoice(request):
    customers = Customer.objects.all()
    context = {
        "customers":customers
    }
    print(request)
    return render (request,"utilisateur/add_invoice.html",context)

def add_article(request):
    
    return render(request,"utilisateur/add_article.html")