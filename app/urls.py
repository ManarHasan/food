from django.urls import path
from . import views

urlpatterns = [
  path("", views.user_form),
  path("login", views.login),
  path("food-table", views.food_table),
  path("user/edit/<int:id>/<int:food_id>", views.edit_profile, name="edit_food")
]
