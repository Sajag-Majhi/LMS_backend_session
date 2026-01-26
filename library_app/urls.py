from django.urls import path
from .views import Read,Home,CreateUser,CreateBook,DeleteUser,DeleteBook,UpdateUser,UpdateBook,EditUser,EditBook,Login,Error,Root_view,Logout

urlpatterns = [
    path('', Root_view, name='root'),
    path('home/',Home, name='home'),
    path('read/',Read, name='read'),
    path('createuser/',CreateUser, name='createUser'),
    path('createbook/',CreateBook, name='createBook'),
    path('deleteuser/', DeleteUser, name='deleteUser'),
    path('deletebook/', DeleteBook, name='deleteBook'),
    path('updateuser/', UpdateUser, name='updateuser'),
    path('updatebook/', UpdateBook, name='updatebook'),
    path('edit/user/<int:user_id>/',EditUser, name='edit_user'),
    path('edit/book/<int:book_id>/',EditBook, name='edit_book'),
    path('login/', Login, name='login'),
    path('logout/', Logout, name='logout'),
    path('error/', Error, name='error'),
]
