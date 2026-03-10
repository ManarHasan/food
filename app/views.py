from django.shortcuts import render, redirect, HttpResponse
from .models import User, create_user
import bcrypt
from django.contrib import messages

# Create your views here.
def user_form(request):
  return render(request, "user_login.html")

def login(request):
  if request.method == "POST":
    errors = User.objects.verify_user(request.POST)
    print(errors)
    if len(errors) > 0:
      for key, value in errors.items():
        messages.error(request, value)
      return redirect("/")
    request.session["name"] = request.POST["name"]
    create_user({
      'first_name': request.POST["name"],
      'last_name': request.POST["name"],
      'password': bcrypt.hashpw(request.POST["password"].encode(), bcrypt.gensalt()).decode(),
      'age': 30
      })
    return redirect("/food-table")
  return redirect("/")

def food_table(request):
  context = {
    "foods": [
      {
        "main_course": "Mulukhiyya",
        "desert": "Qatayef",
        "drink": "Water"
      },
      {
        "main_course": "Maqluba",
        "desert": "Qatayef",
        "drink": "Orange Juice"
      },
      {
        "main_course": "Mansaf",
        "desert": "Qatayef",
        "drink": "Coffee"
      },
    ]
  }
  return render(request, "food_table.html", context)

def edit_profile(request, id, food_id):
  print(id, food_id)
  return HttpResponse("Hello")
