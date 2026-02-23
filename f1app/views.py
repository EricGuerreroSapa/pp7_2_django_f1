from django.shortcuts import render, get_object_or_404, redirect
from .models import Escuderia
from .forms import EscuderiaForm, PilotoFormSet


def lista_escuderias(request):
    escuderias = Escuderia.objects.all()
    return render(request, 'f1app/lista.html', {'escuderias': escuderias})


def detalle_escuderia(request, pk):
    escuderia = get_object_or_404(Escuderia, pk=pk)
    return render(request, 'f1app/detalle.html', {'escuderia': escuderia})


def crear_escuderia(request):
    if request.method == "POST":
        form = EscuderiaForm(request.POST)
        if form.is_valid():
            escuderia = form.save()
            formset = PilotoFormSet(request.POST, instance=escuderia)
            if formset.is_valid():
                formset.save()
                return redirect('lista')
    else:
        form = EscuderiaForm()
        formset = PilotoFormSet()

    return render(request, 'f1app/form_escuderia.html', {
        'form': form,
        'formset': formset,
        'modo': 'crear'
    })


def editar_escuderia(request, pk):
    escuderia = get_object_or_404(Escuderia, pk=pk)

    if request.method == "POST":
        form = EscuderiaForm(request.POST, instance=escuderia)
        formset = PilotoFormSet(request.POST, instance=escuderia)
        if form.is_valid() and formset.is_valid():
            form.save()
            formset.save()
            return redirect('detalle', pk=escuderia.pk)
    else:
        form = EscuderiaForm(instance=escuderia)
        formset = PilotoFormSet(instance=escuderia)

    return render(request, 'f1app/form_escuderia.html', {
        'form': form,
        'formset': formset,
        'modo': 'editar'
    })


def eliminar_escuderia(request, pk):
    escuderia = get_object_or_404(Escuderia, pk=pk)
    escuderia.delete()
    return redirect('lista')
