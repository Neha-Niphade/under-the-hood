import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
def book_list(request):

    books = [
        {
            "id": 1,
            "title": "Atomic Habits",
            "author": "James Clear"
        },
        {
            "id": 2,
            "title": "Deep Work",
            "author": "Cal Newport"
        }
    ]

    return JsonResponse({
        "message": "Books fetched successfully",
        "books": books
    })

@csrf_exempt
def add_book(request):
    if request.method == "POST":
        data = json.loads(request.body)

        title = data.get("title")
        author = data.get("author")

        return JsonResponse({
            "message": "Book received successfully",
            "title": title,
            "author": author
        })

    return JsonResponse({"error": "POST method required"}, status=405)