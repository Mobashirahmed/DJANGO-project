from django.http import HttpResponse
from django.shortcuts import render

def calculator(request):
    result = ''
    try:
        if request.method == "POST":
            n1 = eval(request.POST.get('num1'))
            n2 = eval(request.POST.get('num2'))
            opr = request.POST.get('operator')
            if opr == "+":
                result = n1 + n2
            elif opr == "-":
                result = n1 - n2
            elif opr == "*":
                result = n1 * n2
            elif opr == "/":
                result = n1 / n2
    except:
        result = "Invalid operation..."
    print(result)
    return render(request,'calculator.html', {'result': result})