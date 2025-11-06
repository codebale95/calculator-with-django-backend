
# I have created this file
from django.http import HttpResponse
from django.shortcuts import render


def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')
def contact(request):
    return render(request, 'contact.html')


def analyze(request):
    #Geting the Numbers
    a = request.POST.get('num1')
    b = request.POST.get('num2')
    a = int(a)
    b = int(b)
    # Check checkbox values
    Addition = request.POST.get('Add', 'off')
    Substract = request.POST.get('subs', 'off')
    Multiply = request.POST.get('multiply', 'off')
    Divide = request.POST.get('divide', 'off')

    #Check which checkbox is on
    if Addition == "on":
        total = a+b
        answer = 'sum'
        params = {'sum': total , 'ans':answer}
        return render(request, 'analyze.html', params)
    elif Substract == "on":
        total = a-b
        answer = 'difference'
        params = {'sum': total , 'ans':answer}
        return render(request, 'analyze.html', params)
    elif Multiply == "on":
        total = a*b
        answer = 'product'
        params = {'sum': total , 'ans':answer}
        return render(request, 'analyze.html', params)     
    elif Divide == "on":
        total = a/b
        answer = 'quotient'
        params = {'sum': total , 'ans':answer}
        return render(request, 'analyze.html', params) 

    else:
        return HttpResponse("Error")
