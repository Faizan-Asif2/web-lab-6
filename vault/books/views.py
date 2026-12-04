from django.views.generic import DetailView, ListView
from .models import Book


class BookDetailView(DetailView):
    model = Book
    template_name = 'books/book_detail.html'
    context_object_name = 'book'


class BookListView(ListView):
    model = Book
    template_name = 'books/book_list.html'
    context_object_name = 'books'

    def get_queryset(self):
        queryset = Book.objects.filter(is_available=True)

        self.search_query = self.request.GET.get('q', '')

        if self.search_query:
            queryset = queryset.filter(
                title__icontains=self.search_query
            )

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['search_query'] = self.search_query

        return context