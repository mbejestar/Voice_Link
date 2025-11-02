from django.contrib import admin
from .models import Province, Municipality, Ward, CommunityMember, Complaint
admin.site.register([Province, Municipality, Ward, CommunityMember, Complaint])
