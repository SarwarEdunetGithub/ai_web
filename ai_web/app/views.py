from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
import google.generativeai as genai

# ⚠️ Put your Gemini API key directly here
genai.configure(api_key="AIzaSyBaI__7mF4_3gre6e-FYPM_mKUvMNcYJxk")

@csrf_exempt
def chat_view(request):
    if request.method == "POST":
        user_message = request.POST.get("message", "")
        if not user_message.strip():
            return JsonResponse({"response": "Please type something."})

        try:
            # Use Gemini 1.5 Flash (fast & free)
            model = genai.GenerativeModel("gemini-1.5-flash")
            response = model.generate_content(user_message)
            bot_reply = response.text.strip()
        except Exception as e:
            bot_reply = f"Error: {str(e)}"

        return JsonResponse({"response": bot_reply})

    return render(request, "chat.html")
