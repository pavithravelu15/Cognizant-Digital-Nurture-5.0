from django.http import JsonResponse

students = [
    {"id": 1, "name": "John"},
    {"id": 2, "name": "Alice"}
]

def student_list(request):
    return JsonResponse(students, safe=False)