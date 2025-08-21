from django.shortcuts import render

def index(request):
    return render(request, "globe/index.html")

def earth(request):
    return render(request, "globe/earth.html")

import os
import json
import openai
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

# Set your API key from environment variable
openai.api_key = os.getenv("OPENAI_API_KEY")

@csrf_exempt
def chatbot(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user_message = data.get("message", "")

        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",  # or "gpt-4" if enabled
                messages=[
                    {"role": "system", "content": "You are a helpful AI assistant."},
                    {"role": "user", "content": user_message},
                ],
                max_tokens=200,
            )
            bot_reply = response["choices"][0]["message"]["content"].strip()
            return JsonResponse({"reply": bot_reply})
        except Exception as e:
            return JsonResponse({"reply": f"Error: {str(e)}"})

    return JsonResponse({"reply": "Only POST requests are allowed."})
