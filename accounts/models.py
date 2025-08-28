from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
# Create your models here.
from django.db.models.signals import post_save
from django.dispatch import receiver

class CustomUserManager(BaseUserManager):
    def create_user(self,first_name,last_name,username,email,password=None):
        if not email:
            raise ValueError('Users must have an email address')
        if not username:
            raise ValueError('Users must have a username')
        user=self.model (
            email=self.normalize_email(email),
            username=username,
            first_name=first_name,
            last_name=last_name,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self,first_name,last_name,username,email,password=None):
        user=self.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=self.normalize_email(email),
            password=password,
        )
        user.is_admin=True
        user.is_staff=True
        user.is_active=True
        user.is_superadmin=True
        user.save(using=self._db)
        return user


class CustomUser(AbstractBaseUser):
    RESTUARANT=1
    CUSTOMER=2

    ROLE_CHOICES=(
        (RESTUARANT,'Restaurant'),
        (CUSTOMER,'Customer'),
    )
    first_name=models.CharField(max_length=30)
    last_name=models.CharField(max_length=30)
    username=models.CharField(max_length=30,unique=True)
    email=models.EmailField(max_length=255,unique=True)
    phonenumber=models.CharField(max_length=15,blank=True)
    
    role=models.PositiveSmallIntegerField(choices=ROLE_CHOICES,blank=True,null=True)
    
    #requried fields
    date_joined=models.DateTimeField(auto_now_add=True)
    last_login=models.DateTimeField(auto_now_add=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now_add=True)
    is_admin=models.BooleanField(default=False)
    is_active=models.BooleanField(default=False)
    is_staff=models.BooleanField(default=False)
    is_superadmin=models.BooleanField(default=False)

    #by defulat for login django use username hence we do USERNAME_FIELD=EMAIL. SO THAT IT TAKES EMAIL AS USERNAME FOR LOGIN.
    USERNAME_FIELD='email'
    REQUIRED_FIELDS=['username','first_name','last_name']

    objects=CustomUserManager()
    
    def __str__(self):
        return self.email
    
    def has_perm(self,perm,obj=None):
        return self.is_admin
    
    def has_module_perms(self,app_label):
        return True
    






class userprofile(models.Model):
    user= models.OneToOneField(CustomUser, on_delete=models.CASCADE ,blank=True, null=True) 
    profile_picture=models.ImageField(upload_to='users/profile_pictures', blank=True, null=True)
    cover_photo=models.ImageField(upload_to='users/cover_photos', blank=True, null=True)
    address=models.CharField(max_length=255, blank=True, null=True)
    phone_number=models.CharField(max_length=15, blank=True, null=True)
    country=models.CharField(max_length=50, blank=True, null=True)
    city=models.CharField(max_length=50, blank=True, null=True)
    state=models.CharField(max_length=50, blank=True, null=True)
    zip_code=models.CharField(max_length=10, blank=True, null=True)
    latitude=models.FloatField(blank=True, null=True)
    longitude=models.FloatField(blank=True, null=True)
    bio=models.TextField(blank=True, null=True)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__ (self):
        return self.user.email if self.user else 'No User'    




# def post_save_create_user_profile_receiver(sender, instance, created, **kwargs):
#     if created:
#         user_profile = userprofile(user=instance)
#         user_profile.save()

# @receiver(post_save, sender=CustomUser)
# def post_save_create_user_profile(sender, instance, created, **kwargs):
#     post_save_create_user_profile_receiver(sender, instance, 






