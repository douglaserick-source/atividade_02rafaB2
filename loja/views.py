from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def produtos(request):
    return render(request, 'loja/produtos.html')

def loja_index(request):
    return render(request, 'loja/loja.html')

def produtos(request):
    
    produtos_lista = [
        {'nome': 'Camiseta', 'preco': 39.90},
        {'nome': 'Calça Jeans', 'preco': 129.90},
        {'nome': 'Boné', 'preco': 45.00},
        {'nome': 'Tênis', 'preco': 219.90},
        {'nome': 'Meia', 'preco': 19.90},
    ]
    
    context = {
        'titulo_da_pagina': 'Vitrine Dinâmica',
        'nome_da_loja': 'Moda & Estilo yes ',
        'produtos': produtos_lista  
    }
    
    return render(request, 'loja/produtos.html', context)