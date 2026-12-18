from django.db import models
from django.db.models import F

class Workshop_Status(models.Model):
    class StatusChoices(models.IntegerChoices):
        Soon = 1,'بزودی'
        In_Progress = 2,'در حال برگذاری'
        Held = 3 ,'برگذار شده'
        Cancelled = 4 ,'لغو شده'
    Workshop_Status_code=models.IntegerField(primary_key=True,choices=StatusChoices.choices,verbose_name="کد وضعیت کارگاه")
    class Meta:
        verbose_name="وضعیت کارگاه"
        verbose_name_plural="وضعیت های کارگاه"
    def __str__(self):
        return self.get_Workshop_Status_code_display() #type: ignore

class Workshop(models.Model):
    Workshop_Code=models.AutoField(primary_key=True,verbose_name="کد کارگاه")
    Workshop_Title=models.CharField(verbose_name="عنوان کارگاه", max_length=50)
    slug=models.SlugField(max_length=101,verbose_name="اسلاگ")
    Workshop_Date_and_Time=models.DateField(verbose_name="تاریخ و زمان برگزاری کارگاه")
    Registration_Date=models.DateField(auto_now_add=True,verbose_name="تاریخ ثبت")
    Workshop_Status_Code=models.ForeignKey(Workshop_Status,on_delete=models.PROTECT,verbose_name="کد وضعیت کارگاه ")
    Instructor_Full_Name=models.CharField(verbose_name="نام و نام خانوادگی مدرس", max_length=50)
    Description=models.TextField(verbose_name="توضیحات")
    Venue=models.CharField(verbose_name="مکان برگزاری", max_length=50)
    Workshop_Report_Text=models.TextField(verbose_name="متن گزارش کارگاه",blank=True,null=True)
    Number_Of_Views=models.IntegerField(default=0,verbose_name="تعداد بازدید")
    class Meta:
        verbose_name="کارگاه"
        verbose_name_plural="کارگاهها"
    def increment_views(self):
        self.Number_Of_Views=F('Number_Of_Views')+1 #type:ignore 
        self.save(update_fields=['Number_Of_Views'])
        
    
    def __str__(self):
        return f"{self.Workshop_Code}\t{self.Workshop_Title}\t{self.Workshop_Date_and_Time}\t{self.Registration_Date}\t{self.Workshop_Status_Code}\t{self.Instructor_Full_Name}\t{self.Description}\t{self.Venue}\t{self.Workshop_Report_Text}\t{self.Number_Of_Views}"

class Workshop_Image_Gallery(models.Model):
    Image_Code=models.AutoField(primary_key=True,verbose_name="کد تصویر")
    Image_Name=models.CharField(verbose_name="نام تصویر", max_length=50)
    Workshop_Code=models.ForeignKey(Workshop,on_delete=models.CASCADE,verbose_name="کد کارگاه")
    class Meta:
            verbose_name="تصویر کارگاه "
            verbose_name_plural="گالری تصاویر کارگاه "
    
    def __str__(self):
        return f"{self.Image_Code}\t{self.Image_Name}\t{self.Workshop_Code}"