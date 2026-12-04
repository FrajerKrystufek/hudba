from django.db.models import Count
from django.shortcuts import render, get_object_or_404
from .models import Hudebnik


def hudebnik_seznam(request):
    hudebnici = Hudebnik.objects.annotate(pocet_pisni=Count("pisne"))
    return render(request, "katalog/hudebnik_seznam.html", {"hudebnici": hudebnici})

def hudebnik_detail(request, pk):
    hudebnik = get_object_or_404(Hudebnik, pk=pk)
    return render(request, "katalog/hudebnik_detail.html", {"hudebnik": hudebnik})




















