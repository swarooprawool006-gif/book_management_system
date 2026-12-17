from django.urls import reverse_lazy
from django.views.generic import(
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)

from .models import Books
class BooksListView(ListView):
    model = Books
    template_name = "books/book_list.html"
    context_object_name = "book_management"

class BooksCreateView(CreateView):
        model = Books
        fields = [
            'name',
            'author',
            'publisher',
            'year'
        ]
        template_name= 'books/book_form.html'
        success_url = reverse_lazy('book_list')

class BooksUpdateView(UpdateView):
        model = Books
        fields =[
            'name',
            'author',
            'publisher',
            'year'
        ]
        template_name = 'books/book_form.html'
        success_url = reverse_lazy('book_list')

class BooksDeleteView(DeleteView):
        model = Books
        template_name = 'books/book_delete.html'
        success_url = reverse_lazy('book_list')