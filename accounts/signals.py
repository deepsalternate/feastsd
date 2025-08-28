from .models import CustomUser,userprofile
from django.db.models.signals import post_save
from django.dispatch import receiver    


@receiver(post_save, sender=CustomUser)
def create_user_profile(sender,instance,created,**kwargs):
    if created:
        print ("Creating user profile for", instance.username)
        userprofile.objects.create(user=instance)
    else:
        try:
            profile=userprofile.objects.get(user=instance)
            profile.save()
        except:
            userprofile.objects.create(user=instance)
            print('Profile created for', instance.username)

