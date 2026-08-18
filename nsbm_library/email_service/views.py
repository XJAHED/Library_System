from django.shortcuts import render
from django.core.mail import send_mail
from rest_framework.decorators import action
import threading
from rest_framework.response import Response
# from nsbm_library.settings import EMAIL_HOST_USER
from AddMember.models import *
import os
import resend


# # Create your views here.


def send_library_notification(subject, message):

    print("===== EMAIL FUNCTION STARTED =====")

    # emails = list(
    #     AddMember.objects.exclude(email='')
    #     .values_list('email', flat=True)
    # )
    
    emails = ["jmd009837@gmail.com"]
    print("EMAIL LIST:", emails)

    if not emails:
        print("NO EMAIL FOUND")
        return None

    try:
        api_key = os.environ.get("RESEND_API_KEY")

        print(
            "RESEND API KEY FOUND:",
            bool(api_key)
        )

        resend.api_key = api_key

        response = resend.Emails.send({
            "from": "Library System <onboarding@resend.dev>",
            "to": emails,
            "subject": subject,
            "html": f"<p>{message}</p>",
        })

        print("RESEND RESPONSE:", response)

        return response

    except Exception as e:
        print("===== RESEND ERROR =====")
        print(type(e).__name__)
        print(str(e))
        raise
    
    
    
def start_library_notification(subject, message):

    print("===== START LIBRARY NOTIFICATION =====")
    return send_library_notification(subject, message)




# def send_library_notification(subject, message):

#         emails = list(
#             AddMember.objects.exclude(email='').values_list('email', flat=True)
#         )
        
#         send_mail(
#             subject,
#             message,
#             EMAIL_HOST_USER,
#             emails,
#             fail_silently=False,
#         )
        
# def start_library_notification(subject, message):
#     thread = threading.Thread(
#         target=send_library_notification,
#         args=(subject, message)
#     )

#     # thread.daemon = True
#     thread.start()


