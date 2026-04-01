from rest_framework.decorators import api_view
from rest_framework.response import Response
from student_app.models import Student
from library_app.models import LibraryRecord
from payment_app.models import Payment

@api_view(['GET'])
def student_summary(request, student_id):
    try:
        student = Student.objects.get(student_id=student_id)
    except Student.DoesNotExist:
        return Response({"error": "Student not found"}, status=404)

    library = LibraryRecord.objects.filter(student_id=student_id).first()
    payments = Payment.objects.filter(student_id=student_id)

    total_paid = sum([p.amount_paid for p in payments])

    data = {
        "student": student.name,
        "course": student.course,
        "email": student.email,
        "library_status": {
            "has_fines": library.has_fines if library else False,
            "amount_due": library.amount_due if library else 0
        },
        "total_paid": total_paid
    }

    return Response(data)