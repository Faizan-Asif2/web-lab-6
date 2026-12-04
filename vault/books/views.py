
from django.http import Http404
from django.core.paginator import InvalidPage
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
    paginate_by = 2

    def get_queryset(self):
        queryset = Book.objects.filter(is_available=True)

        self.search_query = self.request.GET.get('q', '')
        self.selected_genre = self.request.GET.get('genre', '')

        if self.search_query:
            queryset = queryset.filter(
                title__icontains=self.search_query
            )

        if self.selected_genre:
            queryset = queryset.filter(
                genre=self.selected_genre
            )

        return queryset

    def paginate_queryset(self, queryset, page_size):
        paginator = self.get_paginator(
            queryset,
            page_size,
            allow_empty_first_page=self.get_allow_empty()
        )

        page_number = self.request.GET.get(self.page_kwarg) or 1

        if page_number == 'last':
            page_number = paginator.num_pages

        try:
            page_obj = paginator.page(page_number)
        except InvalidPage:
            raise Http404("Invalid page.")

        return (
            paginator,
            page_obj,
            page_obj.object_list,
            paginator.num_pages > 1
        )

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['search_query'] = self.search_query
        context['selected_genre'] = self.selected_genre
        context['genres'] = Book.GENRES

        query_params = self.request.GET.copy()
        query_params.pop('page', None)

        context['query_params'] = query_params.urlencode()

        return context
