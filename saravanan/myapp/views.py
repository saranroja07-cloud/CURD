from django.shortcuts import render

def churn_Rate(request):
    i = float(request.POST.get('initialcust', '0'))
    p = float(request.POST.get('presentcust', '0'))
    churn = p / i * 100 if request.method == 'POST' and i != 0 else 0
    print("initialcust =", i)
    print("presentcust =", p)
    print("churn rate =", churn)
    return render(request, 'myapp/crud.html', {'i': i, 'p': p, 'churn': churn})

# Create your views here.
