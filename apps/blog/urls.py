from django.urls import path

from .views import PostDetailView, PostListView, PostPreviewView, QuoteListView

app_name = "blog"

urlpatterns = [
    path("articulos/", PostListView.as_view(), name="post_list"),
    path("articulos/categoria/<slug:slug>/", PostListView.as_view(), name="category_list"),
    path("articulos/etiqueta/<slug:slug>/", PostListView.as_view(), name="tag_list"),
    path("articulos/preview/<slug:slug>/", PostPreviewView.as_view(), name="post_preview"),
    path("articulos/<slug:slug>/", PostDetailView.as_view(), name="post_detail"),
    path("frases/", QuoteListView.as_view(), name="quote_list"),
]
