from django.db import models

# Create your models here.
class Hotel(models.Model):
    name = models.CharField(max_length=50)
    # inside media folder,it creates a folder images 
    hotel_Main_Img = models.ImageField(upload_to='images/') 

    def __str__(self):
        # to display name in admin panel. 
        return self.name