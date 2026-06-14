from app.celery_app import celery
from app.utils.email import send_email


@celery.task
def send_booking_email(
        to_email: str,
        username: str,
        room_name: str
):

    send_email(to_email=to_email,
               subject="Booking Создана",
               body=f'''
Привет {username}!

Твоя конференция было создана успешно

Комната: {room_name}
''')
    
    return 'email sent'