class ItemBiblioteca:
    def __init__(self, titulo: str, codigo: int):
        self.titulo = titulo
        self.codigo = codigo
        self.disponivel = True

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            print(f"O item '{self.titulo}' foi emprestado com sucesso.")
        else:
            print(f"O item '{self.titulo}' já está emprestado.")

    def devolver(self):
        if not self.disponivel:
            self.disponivel = True
            print(f"O item '{self.titulo}' foi devolvido com sucesso.")
        else:
            print(f"O item '{self.titulo}' já está disponível no acervo.")


class Livro(ItemBiblioteca):
    def __init__(self, titulo: str, codigo: int, autor: str, num_paginas: int):
        super().__init__(titulo, codigo)
        self.autor = autor
        self.num_paginas = num_paginas


class Usuario:
    def __init__(self, nome: str):
        self.nome = nome
        self.itens_emprestados = []

    def pegar_item(self, item: ItemBiblioteca):
        if item.disponivel:
            item.emprestar()
            self.itens_emprestados.append(item)
        else:
            print(f"Não foi possível pegar '{item.titulo}'. O item não está disponível.")

    def devolver_item(self, item: ItemBiblioteca):
        if item in self.itens_emprestados:
            item.devolver()
            self.itens_emprestados.remove(item)
        else:
            print(f"O item '{item.titulo}' não está na lista de emprestados de {self.nome}.")

    def ver_historico(self):
        print(f"\n--- Itens em posse de {self.nome} ---")
        if not self.itens_emprestados:
            print("Nenhum item emprestado no momento.")
        else:
            for item in self.itens_emprestados:
                print(f"- {item.titulo}")

livro1 = Livro("1867", 195, "Jalambipau", 328)
Usuario1 = Usuario("Nicolas")

Usuario1.pegar_item(livro1)
Usuario1.ver_historico()

Usuario1.devolver_item(livro1)
Usuario1.ver_historico()