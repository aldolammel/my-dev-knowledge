#### Python > Django > API > Serializers
# Serialization, bidirectional, deserialization

---
## Before:
- What is Serializers: [/python/web-development/django/3-2-views-and-API/\_serializer-class-model](/python/web-development/django/3-2-views-and-API/_serializer-class-model.md)
- Assuming you are using *Django REST-Framework*.

---

Direction is controlled by `read_only` / `write_only` on the fields, not by the serializer class itself.

---
## Only sending data (Serialization / Outbound / Read-Only):
```python
from rest_framework import serializers


class ProcedureCardSerializer(serializers.Serializer):
    """Outbound-only serializer for procedure catalog cards."""

    # Explicit Fields declaration:
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(read_only=True)
    platform = serializers.SlugRelatedField(slug_field="slug", read_only=True)
    language = serializers.SlugRelatedField(slug_field="code", read_only=True)
    aircraft_model = serializers.StringRelatedField(read_only=True)


# Usage: delivering data out
payload = ProcedureCardSerializer(procedure_instance).data
```

---
## Sending and receiving data (Bidirectional / Read + Write):
```python
from rest_framework import serializers


class ProcedureDetailSerializer(serializers.ModelSerializer):
    """Bidirectional serializer for viewing and updating a Procedure."""

    class Meta:
        model = Procedure
        fields = [
            "id",
            "title",
            "platform",
            "language",
            "aircraft_model",
            "proc_type",
        ]
        read_only_fields = ["id"]


# Usage:
# 1. Sending data out to populate the form:
initial_data = ProcedureDetailSerializer(procedure_instance).data

# 2. Receiving updated data and saving:
serializer = ProcedureDetailSerializer(procedure_instance, data=request.data, partial=True)
serializer.is_valid(raise_exception=True)
updated_procedure = serializer.save()  # for creation: serializer.save(author=request.user)
# PUT (full update): omit partial=True
# PATCH (partial update): partial=True
```

---
## Only receiving data (Deserialization / Inbound / Write-Only):
A plain Serializer has no `create()`/`update()`, so `.save()` raises `NotImplementedError`. Use `validated_data` directly, or implement `create()`/`update()`.
```python
from rest_framework import serializers


class ProcedureReportSerializer(serializers.Serializer):
    """Inbound-only serializer for submitting a procedure report."""

    # Explicit Fields declaration:
    reason = serializers.CharField(max_length=120, write_only=True)
    details = serializers.CharField(max_length=2000, write_only=True)

    def validate_details(self, value: str) -> str:
        cleaned = value.strip()
        if len(cleaned) < 10:
            raise serializers.ValidationError("Please provide at least 10 characters.")
        return cleaned


# Usage: receiving and validating incoming data
serializer = ProcedureReportSerializer(data=request.data)
serializer.is_valid(raise_exception=True)
report_data = serializer.validated_data  # {"reason": ..., "details": ...}
```

---



