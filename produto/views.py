from django.shortcuts import render, redirect

from produto.models import Produto


def cadastrar(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        descricao = request.POST.get('descricao')
        imagem = request.FILES.get('imagem')

        if nome and descricao and imagem:
            produto = Produto(nome=nome, descricao=descricao, imagem=imagem)
            produto.save()
            return redirect('cadproduto.html')

    return render(request, 'cadproduto.html')