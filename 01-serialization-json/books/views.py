import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Book
def book_list(request):
    books = Book.objects.all()

    book_data = []

    for book in books:
        book_data.append({
            "id": book.id,
            "title": book.title,
            "author": book.author
        })

    return JsonResponse({
        "books": book_data
    })

@csrf_exempt
def add_book(request):
    if request.method == "POST":
        data = json.loads(request.body)

        book = Book.objects.create(
            title=data.get("title"),
            author=data.get("author")
        )

        return JsonResponse({
            "message": "Book saved successfully",
            "id": book.id,
            "title": book.title,
            "author": book.author
        })

    return JsonResponse({"error": "POST method required"}, status=405)
'''
It creates a new Book record and saves it directly to the database.
- Book → our model.
- objects → Django's database manager.
- create() → creates and saves a record.
- book.id → automatically generated ID.'''

@csrf_exempt
def delete_book(request, book_id):
    if request.method == "DELETE":
        try:
            book = Book.objects.get(id=book_id)
            book.delete()

            return JsonResponse({
                "message": "Book deleted successfully"
            })

        except Book.DoesNotExist:
            return JsonResponse({
                "error": "Book not found"
            }, status=404)

    return JsonResponse({"error": "DELETE method required"}, status=405)

@csrf_exempt
def update_book(request, book_id):
    if request.method == "PUT":
        try:
            book = Book.objects.get(id=book_id)

            data = json.loads(request.body)

            book.title = data.get("title", book.title)
            book.author = data.get("author", book.author)

            book.save()

            return JsonResponse({
                "message": "Book updated successfully",
                "id": book.id,
                "title": book.title,
                "author": book.author
            })

        except Book.DoesNotExist:
            return JsonResponse({"error": "Book not found"}, status=404)

    return JsonResponse({"error": "PUT method required"}, status=405)