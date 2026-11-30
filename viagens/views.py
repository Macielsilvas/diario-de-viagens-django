from django.shortcuts import render, redirect, get_object_or_404
from .models import Viagem


def home(request):
    viagens = Viagem.objects.all()

    return render(
        request,
        'viagens/home.html',
        {'viagens': viagens}
    )


def favoritar(request, id):
    viagem = get_object_or_404(Viagem, id=id)

    viagem.favorita = True
    viagem.save()

    return redirect('home')