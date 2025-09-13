'''Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))'''

from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from .views import inicio, historia, home, maispedidos

urlpatterns = [
    path('',inicio),
    path('home/', home, name='home'),
    path('historia/', historia, name='historia'),
    path('maispedidos/', maispedidos, name='maispedidos'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

