from django.db.models.signals import post_delete
from django.dispatch import receiver
import os
from django.conf import settings
from .models import Transport, House, Buyum, Hayvon, Xizmat

@receiver(post_delete, sender=Transport)
@receiver(post_delete, sender=House)
@receiver(post_delete, sender=Buyum)
@receiver(post_delete, sender=Hayvon)
@receiver(post_delete, sender=Xizmat)
def delete_related_files(sender, instance, **kwargs):
    for image_field in ['image1', 'image2', 'image3', 'image4', 'image5', 'image6']:
        image = getattr(instance, image_field)
        if image and image.name:
            file_path = os.path.join(settings.MEDIA_ROOT, image.name)
            if os.path.isfile(file_path):
                os.remove(file_path)

