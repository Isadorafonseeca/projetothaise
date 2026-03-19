from django.shortcuts import render, get_object_or_404, redirect
from .models import Livro
from .forms import LivroForm, ConsultaForm


def home(request):
	return render(request, 'home/index.html')


def cadastrar(request):
	if request.method == 'POST':
		form = LivroForm(request.POST)
		if form.is_valid():
			livro = form.save()
			return redirect('home:cadastro_confirm', pk=livro.pk)
	else:
		form = LivroForm()
	return render(request, 'home/cadastrar.html', {'form': form})


def cadastro_confirm(request, pk):
	livro = get_object_or_404(Livro, pk=pk)
	return render(request, 'home/cadastro_confirm.html', {'livro': livro})


def consultar(request):
	form = ConsultaForm()
	return render(request, 'home/consultar.html', {'form': form})


def consulta_resultado(request):
	nome = request.GET.get('nome') or request.POST.get('nome')
	resultados = []
	if nome:
		resultados = Livro.objects.filter(titulo__icontains=nome)
	return render(request, 'home/consulta_resultado.html', {'resultados': resultados, 'nome': nome})


def listar(request):
	livros = Livro.objects.all().order_by('-criado_em')
	return render(request, 'home/listar.html', {'livros': livros})


def detalhe(request, pk):
	livro = get_object_or_404(Livro, pk=pk)
	return render(request, 'home/detalhe.html', {'livro': livro})


def excluir_confirm(request, pk):
	livro = get_object_or_404(Livro, pk=pk)
	if request.method == 'POST':
		livro.delete()
		return redirect('home:listar')
	return render(request, 'home/excluir_confirm.html', {'livro': livro})


def sobre(request):
	return render(request, 'home/sobre.html')


def contato(request):
	return render(request, 'home/contato.html')
