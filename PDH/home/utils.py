import time
import random
from django.core.mail import send_mail
from django.conf import settings

def send_email_to_retailer(retailer_email, order_name, quantity, wholesaler_org_name):
    subject = "Order placed successfully"
    message = f"Your order for {order_name} for quantity : {quantity} is placed successfully to {wholesaler_org_name}."
    from_email = settings.EMAIL_HOST_USER
    recipient_list = [f'{retailer_email}']
    send_mail(subject, message, from_email, recipient_list)

def send_email_to_wholesaler(wholesaler_email, order_name, quantity, retailer_org_name):
    subject = "New Order Received"
    message = f"You have received a new order of {order_name} for quantity : {quantity} from {retailer_org_name}."
    from_email = settings.EMAIL_HOST_USER
    recipient_list = [f'{wholesaler_email}']
    send_mail(subject, message, from_email, recipient_list)

def generate_otp():
    return str(random.randint(100000, 999999))

def send_email_reset_otp(otp, user):
    subject = "OTP"
    message = f"Your otp for changing password is {otp}"
    from_email = settings.EMAIL_HOST_USER
    recipient_list = [f'{user}']
    send_mail(subject, message, from_email, recipient_list)