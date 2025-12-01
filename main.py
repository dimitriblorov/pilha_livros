from autor import Autor
from livro import Livro
from lista_autores import ListaAutores
from pilha_livros import PilhaLivros


lista_aut = ListaAutores()
a1 = Autor(1, "J.R.R. Tolkien")
a2 = Autor(2, "George Orwell")
a3 = Autor(3, "Machado de Assis")

lista_aut.adicionar_autor(a1)
lista_aut.adicionar_autor(a2)
lista_aut.adicionar_autor(a3)

lista_aut.imprimir()
print()


pilha = PilhaLivros()

l1 = Livro("O Senhor dos Anéis", a1)
l2 = Livro("1984", a2)
l3 = Livro("Dom Casmurro", a3)

pilha.adicionar(l1)
pilha.adicionar(l2)
pilha.adicionar(l3)

pilha.imprimir()
print("\nRemovendo um livro...\n")

rem = pilha.remover()
print("Livro removido:", rem)

print("\nPilha atualizada:")
pilha.imprimir()