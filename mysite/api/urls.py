from django.urls import path
from . import views

urlpatterns = [
    path(
        "blogposts/",
        view=views.BlogPostListCreate.as_view(),
        name="blogpost-view-create",
    ),
    path(
        "blogposts/<int:pk>/",
        views.BlogPostRetrieveUpdateDestroy.as_view(),
        name="retrieve_update_delete",
    ),
]
