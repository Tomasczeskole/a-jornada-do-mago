# InimigoFactory.py - padrão Factory: cria um inimigo só pelo nome do tipo
from jogo.Boss import Boss
from jogo.Const import ESCALA, INIMIGOS
from jogo.Inimigo import InimigoComum
from jogo.Recursos import carregar_imagem


class InimigoFactory:

    @staticmethod
    def criar(tipo, posicao, alvo):
        if tipo not in INIMIGOS:
            raise ValueError("Tipo de inimigo desconhecido: " + tipo)
        dados = INIMIGOS[tipo]
        if tipo == 'boss':
            imagem = carregar_imagem(dados['imagem'], ESCALA * 2)   # o boss é 2x maior
            return Boss(imagem, posicao, alvo, dados['vida'], dados['velocidade'], dados['dano'])
        imagem = carregar_imagem(dados['imagem'])
        return InimigoComum(imagem, posicao, alvo, dados['vida'], dados['velocidade'], dados['dano'])
