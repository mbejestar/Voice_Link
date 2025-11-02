from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib import messages
from .models import Complaint, CommunityMember

def complaint_list(request):
    qs = Complaint.objects.select_related("ward__municipality__province","member__user").all()
    return render(request, "complaints/complaint_list.html", {"complaints": qs})

@login_required
def complaint_create(request):
    from .forms import ComplaintForm
    if request.method == "POST":
        form = ComplaintForm(request.POST, request.FILES)
        if form.is_valid():
            cm, _ = CommunityMember.objects.get_or_create(user=request.user)
            obj = form.save(commit=False)
            obj.member = cm
            obj.save()
            messages.success(request, "Complaint submitted.")
            return redirect("complaint_list")
    else:
        form = ComplaintForm()
    return render(request, "complaints/complaint_create.html", {"form": form})

@login_required
def complaint_upvote(request, pk):
    c = get_object_or_404(Complaint, pk=pk)
    c.upvotes.add(request.user)
    messages.info(request, "Upvoted.")
    return redirect("complaint_list")
