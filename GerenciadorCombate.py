# GerenciadorCombate.py - padrão Mediator: todas as colisões e danos passam por aqui
class GerenciadorCombate:

    def processar(self, mago, inimigos, projeteis):
        for projetil in projeteis:
            if not projetil.ativo:
                continue
            if projetil.do_jogador:
                # Bola de fogo: acerta o primeiro inimigo que encostar
                for inimigo in inimigos:
                    if inimigo.esta_vivo() and projetil.rect.colliderect(inimigo.rect):
                        projetil.acertar(inimigo)
                        break
            elif projetil.rect.colliderect(mago.rect):
                # Bola de sombra do Boss acertou o Mago
                projetil.acertar(mago)

        # Inimigo encostou no Mago
        for inimigo in inimigos:
            if inimigo.esta_vivo() and inimigo.rect.colliderect(mago.rect):
                mago.receber_dano(inimigo.dano)
