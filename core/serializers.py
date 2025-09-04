from rest_framework import serializers
from django.contib.auth import authenticate
from .models import User, Patient, Doctor, PatientDoctorMapping

class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ('id', 'name', 'email', 'password')

    def create(self, validated_data):
        user = User.onjects.create_user(
            email=validated_data['email'],
            name=validated_data['name'],
            password=validated_data['password']
            username=validated_data['email']
        )
        return user
    
class UserLoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self,data):
        email=serializers.EmailField()
        password=serializers.CharField(write_only=True)

        def validate(self,data):
            email=data.get('email')
            password=data.get('password')

            if email and password:
                user=authenticate(username=email, password=password)
                if not user:
                    raise serializers.validationError("Invalid Credentials")
                else:
                    raise serializers.ValidationError("Email and password are required")
                
                data['user']=user
                return data
            
class PatientSerializer(serializers.ModelSerializer):
    class meta:
        model = Patient
        fields = '__all__'
        read_only_fields=('user', 'created_at', 'updated_at')

class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    patient_name=serializers.CharField(source='patient.name', read_only=True)
    doctor_name=serializers.CharField(source='doctor.name', read_only=True)
    doctor_specialization=serializers.CharField(source='doctor.specialization', read_only=True)

    class Meta:
        model = PatientDoctorMapping
        fields = '__all__'
        read_only_fields = ('assigned_date',)