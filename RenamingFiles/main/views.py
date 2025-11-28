import json

from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt


# Create your views here.

@csrf_exempt
def create_user(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user_name = data.get("user_name")
        age = data.get("age")
        email = data.get("email")
        password = data.get("password")
        return JsonResponse({"message": f"Пользователь {user_name}, {age}, {email}, {password} создан!" })
    else:
        return JsonResponse({"error": "Требуется POST запрос"}, status=400)
