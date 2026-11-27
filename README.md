# EX.No: 03 DEVELOP A DJANGO-BASED CRUD APPLICATION
## Date:10/11/2026
## AIM

To develop a Django-based web application that performs CRUD (Create, Read, Update, and Delete) operations on student records.

## ALGORITHM

1. Create a Django project and an application.
2. Define the `Student` model with the required fields (Name and Email).
3. Run migrations to create the database table.
4. Configure URL routing for Home, Add, Update, and Delete operations.
5. Create the `home()` view to retrieve and display all student records.
6. Create the `add()` view to insert a new student record into the database.
7. Create the `update()` view to modify an existing student record using its ID.
8. Create the `delete()` view to remove a student record using its ID.
9. Design the HTML page with separate forms/buttons for Add, View, Update, and Delete operations.
10. Run the Django development server and perform all CRUD operations through the web browser.

## PROGRAM
```
<html>
<head>
    <title>webpage</title>
</head>
<body>
    <h1>Saravanan Mani(26018165)</h1>
    <form method="post">
        {% csrf_token %}
        <label>initialcust</label>
        <input type="number" name="initialcust" value="{{i}}"><br><br>
        <label>presentcust</label>
        <input type="number" name="presentcust" value="{{p}}"><br><br>
        <input type="submit" value="calculate"><br><br>
        <label>churn rate</label>
        <input type="number" value="{{churn}}">
    </form>
</body>
</html>

views.py

from django.shortcuts import render
from django.shortcuts import render

def churn_Rate(request):
    i = float(request.POST.get('initialcust', '0'))
    p = float(request.POST.get('presentcust', '0'))
    churn = p / i * 100 if request.method == 'POST' and i != 0 else 0
    print("initialcust =", i)
    print("presentcust =", p)
    print("churn rate =", churn)
    return render(request, 'myapp/math.html', {'i': i, 'p': p, 'churn': churn})

urls.py
from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.churn_Rate, name='churn_Rate'),
]
```
## OUTPUT
![alt text](image.png)
![alt text](image-1.png)
## RESULT

A Django-based CRUD web application was successfully developed to perform Create, Read, Update, and Delete operations on student records using SQLite as the backend database.


