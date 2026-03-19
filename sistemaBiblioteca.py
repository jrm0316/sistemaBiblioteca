from abc import ABC, abstractmethod
from datetime import datetime


# =========================
# Interface Transacao
# =========================
class Transacao(ABC):

    @abstractmethod
    def registrar(self, leitor):
        pass


# =========================
# Transações
# =========================
class Emprestimo(Transacao):
    def __init__(self, livro):
        self.livro = livro

    def registrar(self, leitor):
        if self.livro.disponivel:
            leitor.adicionar_emprestimo(self.livro)
            self.livro.disponivel = False
            leitor.historico.adicionar_transacao(self)
            print(f"Livro '{self.livro.titulo}' emprestado para {leitor.nome}.")
        else:
            print(f"Livro '{self.livro.titulo}' não está disponível.")


class Devolucao(Transacao):
    def __init__(self, livro):
        self.livro = livro

    def registrar(self, leitor):
        if leitor.remover_emprestimo(self.livro):
            self.livro.disponivel = True
            leitor.historico.adicionar_transacao(self)
            print(f"Livro '{self.livro.titulo}' devolvido por {leitor.nome}.")
        else:
            print(f"{leitor.nome} não tem o livro '{self.livro.titulo}' para devolver.")


# =========================
# Histórico
# =========================
class Historico:
    def __init__(self):
        self.transacoes = []

    def adicionar_transacao(self, transacao):
        self.transacoes.append({
            "tipo": transacao.__class__.__name__,
            "livro": transacao.livro.titulo,
            "data": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
        })


# =========================
# Livro
# =========================
class Livro:
    def __init__(self, titulo):
        self.titulo = titulo
        self.disponivel = True


# =========================
# Leitor base
# =========================
class Leitor:
    def __init__(self, nome):
        self.nome = nome
        self.emprestimos = []
        self.historico = Historico()

    def adicionar_emprestimo(self, livro):
        self.emprestimos.append(livro)

    def remover_emprestimo(self, livro):
        if livro in self.emprestimos:
            self.emprestimos.remove(livro)
            return True
        return False


# =========================
# Aluno
# =========================
class Aluno(Leitor):
    def __init__(self, nome, matricula):
        super().__init__(nome)
        self.matricula = matricula


# =========================
# Professor
# =========================
class Professor(Leitor):
    def __init__(self, nome, siape):
        super().__init__(nome)
        self.siape = siape


# =========================
# Exemplo de uso
# =========================
if __name__ == "__main__":
    # Criando livros
    livro1 = Livro("Dom Quixote")
    livro2 = Livro("Guerra e Paz")

    # Criando leitores
    aluno = Aluno("Ana", "2023001")
    professor = Professor("Dr. Carlos", "SIAPE1234")

    # Transações
    emprestimo1 = Emprestimo(livro1)
    emprestimo2 = Emprestimo(livro2)
    devolucao1 = Devolucao(livro1)

    # Ana pega Dom Quixote
    emprestimo1.registrar(aluno)

    # Carlos tenta pegar Dom Quixote (não disponível)
    emprestimo1.registrar(professor)

    # Carlos pega Guerra e Paz
    emprestimo2.registrar(professor)

    # Ana devolve Dom Quixote
    devolucao1.registrar(aluno)

    # Carlos agora pode pegar Dom Quixote
    emprestimo1.registrar(professor)

    # Mostrando histórico de Ana
    print("\nHistórico de Ana:")
    for t in aluno.historico.transacoes:
        print(t)

    # Histórico do Carlos
    print("\nHistórico do Carlos:")
    for t in professor.historico.transacoes:
        print(t)