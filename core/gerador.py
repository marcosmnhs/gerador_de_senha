import random
import string

class GeraSenha():
    def gera_senha(self, tamanho, maiusculas=False, digitos=False, especiais=False):
        """Gera uma senha aleatória com o tamanho especificado."""
        caracteres_minusculos = string.ascii_lowercase
        caracteres_maiusculos = string.ascii_uppercase
        caracteres_numericos = string.digits
        caracteres_especiais = string.punctuation

        caracteres = caracteres_minusculos

        if maiusculas:
            caracteres = caracteres + caracteres_maiusculos
        if digitos:
            caracteres = caracteres + caracteres_numericos
        if especiais:
            caracteres = caracteres + caracteres_especiais

        senha = ''.join(random.choice(caracteres) for _ in range(tamanho))
        return senha