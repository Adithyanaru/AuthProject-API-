from myapp.models import User
from rest_framework import serializers  
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'name', 'email', 'username', 'password']
        extra_kwargs = {'password': {'write_only': True}}
    def create(self, validated_data):
        pswd = validated_data.pop('password',None)
        instanace = self.Meta.model(**validated_data)
        if pswd is not None:
            instanace.set_password(pswd)    
        instanace.save()
        return instanace