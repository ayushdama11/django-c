from django.shortcuts import render, HttpResponse
from . import forms

def home(request):
    return render(request, "home.html")

def help(request):
    return render(request, "help.html")

def about(request):
    return render(request, "about.html")

def base(request):
    return render(request, "base.html")

def userform(request):
    output = ""
    try:
        f = request.GET["first"]
        l = request.GET["last"]
        output = f+" "+l
    except:
        pass
    return render(request, "form.html", {"output": output})

def sumnums(request):
    output = ""
    try:
        if request.POST.get("num1") == "":
            return render(request, "form2.html", {"error1" : True})

        if request.POST.get("num2") == "":
            return render(request, "form2.html", {"error2" : True})

        n1 = int(request.POST["num1"])
        n2 = int(request.POST["num2"])
        output = n1+n2
    except:
        pass
    return render(request, "form2.html", {"output": output})

def userform2(request):
    n1=0
    n2=0
    n3=0
    try:
        n1 = request.POST["name"]
        n2 = request.POST["city"]
        n3 = request.POST["phone"]
    
    except:
        pass
    return render(request, "userform.html", {"req": request, "n1": n1, "n2": n2, "n3": n3})

def userInputForm(request):
    f = forms.userInput()
    fullname = ""
    ph = ""

    if request.method=="POST":
        fn = request.POST.get("first_name", "")
        ln = request.POST.get("last_name", "")
        ph = request.POST.get("phone", "")

        fullname = fn+" "+ln

        print(fn, ln, ph)

    return render(request, "form4.html", {"form": f, "fullname": fullname, "phone": ph})