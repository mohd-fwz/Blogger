from django.urls import path
from . import views
urlpatterns = [
    path('login_page/',views.login_page,name='login_page'),
    path('register_page/',views.register_page,name='register_page'),
    path('logout_page/',views.logout_page,name='logout_page'),
    path('home/',views.home,name='home'),
    path('createNewBlog/',views.createNewBlog,name='createNewBlog'),
    path('<int:id>/updateBlog/',views.updateBlog,name='updateBlog'),
    path('<int:id>/deleteBlog/',views.deleteBlog,name='deleteBlog'),
    path('searchBlog/',views.searchBlog,name='searchBlog'),
    path('<int:id>/commentSection/',views.commentSection,name='commentSection')
]