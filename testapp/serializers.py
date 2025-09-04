from rest_framework import serializers
from .models import Calculation
from django.contrib.auth.models import User

class CalculationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Calculation
        fields = ['id', 'input1', 'input2', 'operation', 'result', 'timestamp', 'user']
        read_only_fields = ['id', 'result', 'timestamp','user']

    def validate_operation(self, value):
        if value not in ['+', '-', '*', '/']:
            raise serializers.ValidationError("Invalid operation. Must be +, -, *, or /")
        return value

    def create(self, validated_data):
        input1 = validated_data['input1']
        input2 = validated_data['input2']
        operation = validated_data['operation']
        user = self.context['request'].user

        try:
            if operation == '+':
                result = input1 + input2
            elif operation == '-':
                result = input1 - input2
            elif operation == '*':
                result = input1 * input2
            elif operation == '/':
                if input2 == 0:
                    raise serializers.ValidationError("Division by zero is not allowed.")
                result = input1 / input2
            else:
                raise serializers.ValidationError("Invalid operation.")

            validated_data['result'] = result
            validated_data['user'] = user
            return Calculation.objects.create(**validated_data)

        except Exception as e:
            raise serializers.ValidationError(str(e))