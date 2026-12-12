from django.db import models

class Department(models.Model):
    department_id  = models.AutoField(primary_key=True)
    department_name = models.CharField(max_length=100)
    department_description = models.TextField()
    def __str__(self):
        return self.department_name

    class Meta:
        db_table="Department"


class Doctor(models.Model):
    doctor_id  = models.AutoField(primary_key=True)
    doctor_name = models.CharField(max_length=100)
    doctor_phone = models.CharField(max_length=100)
    doctor_email = models.CharField(max_length=100)
    doctor_address = models.CharField(max_length=100)
    doctor_department = models.ForeignKey(Department, on_delete=models.CASCADE)
    doctor_qualification = models.CharField(max_length=100)
    doctor_age = models.CharField(max_length=100)
   

    class Meta:
        db_table="Doctor"



class Nurse(models.Model):
    nurse_id = models.AutoField(primary_key=True)
    nurse_name = models.CharField(max_length=100)
    nurse_phone = models.CharField(max_length=100)
    nurse_email = models.CharField(max_length=100)
    nurse_address = models.CharField(max_length=100)
    nurse_qualification = models.CharField(max_length=100)

    class Meta:
        db_table = "Nurse"



class Patient(models.Model):
    patient_id = models.AutoField(primary_key=True)
    patient_name = models.CharField(max_length=100)
    patient_age = models.CharField(max_length=100)
    patient_DOB = models.CharField(max_length=100)
    patient_address = models.CharField(max_length=100)
    pincode = models.CharField(max_length=100)
    patient_phonenumber = models.CharField(max_length=100)
    patient_username = models.CharField(max_length=100)

    class Meta:
        db_table = "Patient"

class Bookings(models.Model):

    booking_id = models.AutoField(primary_key=True)
    doctor_id = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient_id = models.ForeignKey(Patient, on_delete=models.CASCADE)
    booking_time = models.CharField(max_length=100)
    booking_date = models.CharField(max_length=100)


    class Meta:
        db_table = "Bookings"


class Review(models.Model):
    review_id = models.AutoField(primary_key=True)
    doctor_id = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient_id = models.ForeignKey(Patient, on_delete=models.CASCADE)
    review_text = models.TextField()

    class Meta:
        db_table = "Review"


class Complaint(models.Model):
    complaint_id = models.AutoField(primary_key=True)
    doctor_id = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    patient_id = models.ForeignKey(Patient, on_delete=models.CASCADE)
    complaint_text = models.TextField()


    class Meta:
        db_table = "Complaint"


class Login(models.Model):
    login_id = models.AutoField(primary_key=True)
    username = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    usertype = models.CharField(max_length=100)
       
    
    class Meta:
        db_table = "Login"