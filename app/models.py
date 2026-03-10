from django.db import models


class UserManager(models.Manager):
  def verify_user(self, postData):
    errors = {}
    if not postData['name']:
      errors["name_required"] = "Name is required"
    if len(postData['name']) < 2:
      errors["name_length"] = "Name must be at least 3 characters long"

    print(errors)
    return errors

# Create your models here.
class User(models.Model):
  first_name = models.CharField(max_length=255)
  last_name = models.CharField(max_length=255)
  age = models.IntegerField()
  password = models.CharField(max_length=255, null=True)
  created_at = models.DateField(auto_now_add=True)
  updated_at = models.DateField(auto_now=True)
  objects = UserManager()

def list_all_users():
  return User.objects.all()

def create_user(data):
  print(data['password'])
  new_user = User.objects.create(
    first_name = data['first_name'],
    last_name = data['last_name'],
    password = data['password'],
    age = data['age'],
  )
  return new_user
