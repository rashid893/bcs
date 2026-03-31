"""brahui_portal/urls.py"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns

urlpatterns = [
    path('i18n/', include('django.conf.urls.i18n')),
]

urlpatterns += i18n_patterns(
    path('admin/',      admin.site.urls),
    path('',            include('apps.core.urls',       namespace='core')),
    path('accounts/',   include('apps.accounts.urls',   namespace='accounts')),
    path('dictionary/', include('apps.dictionary.urls', namespace='dictionary')),
    path('culture/',    include('apps.culture.urls',    namespace='culture')),
    path('gallery/',    include('apps.gallery.urls',    namespace='gallery')),
    path('foods/',      include('apps.foods.urls',      namespace='foods')),
    path('stories/',    include('apps.stories.urls',    namespace='stories')),
    path('blog/',       include('apps.blog.urls',       namespace='blog')),
    path('contact/',    include('apps.contact.urls',    namespace='contact')),
    path('pages/',      include('apps.pages.urls',      namespace='pages')),
    prefix_default_language=False,
)

urlpatterns += static(settings.MEDIA_URL,  document_root=settings.MEDIA_ROOT)
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

handler404 = 'apps.core.views.error_404'
handler500 = 'apps.core.views.error_500'
