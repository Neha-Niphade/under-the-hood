from django.http import JsonResponse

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