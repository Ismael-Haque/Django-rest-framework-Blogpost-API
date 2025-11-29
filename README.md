# Steps to create Django Rest api.
1. Create **requirements.txt** file and inside it write the following python packages.
    - *django*
    - *djangorestframework*
    - *environs*
2. After that run `pip install -r requirements.txt` to install all the packages mentioned in the **requirements.txt** file.
3. Create a django project: `django-admin startproject name_of_project`
4. Create an app within the project folder (ex. *mysite*)
    - `python manage.py startapp app_name`
5. Add the name of the app to the `INSTALLED_APPS` list in **settings.py**
6. Create a **serializer.py** file inside the *app_name* app. In this case it's **api**. Serializers convert *models* to *json* data.
7. Now that we have **models.py** and **serializers.py** we need to create *django restframework views* in **views.py** by subclassing this class `generics.ListCreateAPIView`
8. Create a **urls.py** inside *api* app.
9. *include* the *url* from the app(*api*) to project **urls.py** file.
10. make migrations: `python manage.py makemigrations`
11. migrate: `python manage.py migrate`
12. Retrieve Update Delete View: use `generics.RetrieveUpdateDestroyAPIView`
    ```
    class BlogPostRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
        queryset = BlogPost.objects.all()
        serializer_class = BlogPostSerializer
        lookup_field = "pk"
    ```
13. delete option in `BlogPostListCreateAPI` view.
    ```
        def delete(self, request, *args, **kwargs):
            BlogPost.objects.all().delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
    ```
14. **Dockerfile** explaining how we run the application
15. **db-script.sh** file to migrate the database
16. **Acornfile** Everything we need to deploy the application