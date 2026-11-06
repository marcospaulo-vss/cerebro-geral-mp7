#!/usr/bin/env python3
"""Testes do que não depende do modelo. Rode: python3 teste/test_organizar.py"""
import pathlib, sys, unittest
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from organizar import formatar_lista as f, plausivel as p, organizar, tirar_muletas as m


class Listas(unittest.TestCase):
    def test_exemplo_do_bolo(self):
        self.assertEqual(f("Exemplo, número 1, faça um bolo, número 2, bato o bolo, número 3, sirva o bolo, número 4, como o bolo."),
                         "Exemplo:\n1. Faça um bolo\n2. Bato o bolo\n3. Sirva o bolo\n4. Como o bolo")
    def test_por_extenso_e_ponto(self):
        self.assertEqual(f("Número um. Ligar pro João. Número dois. Mandar a proposta."), "1. Ligar pro João\n2. Mandar a proposta")
    def test_ordinal(self):
        self.assertEqual(f("Primeiro, abra o painel. Segundo, confira os leads."), "1. Abra o painel\n2. Confira os leads")
    def test_digito(self):
        self.assertEqual(f("1. Abra o painel. 2. Confira os leads."), "1. Abra o painel\n2. Confira os leads")
    def test_passo(self):
        self.assertEqual(f("Passo 1: abrir o app, passo 2: fazer login"), "1. Abrir o app\n2. Fazer login")
    def test_nao_e_lista(self):
        for t in ("Comprei 1, 2 ou 3 unidades.", "O número 1 do ranking é o João.", "O segundo colocado chegou primeiro, depois de tudo.",
                  "Moro na rua número 2 e trabalho no número 1.", "Ganhei o primeiro prêmio e o segundo."):
            self.assertEqual(f(t), t)


class Muletas(unittest.TestCase):
    def test_tira(self):
        self.assertEqual(m("Eu estou usando, né? Ele organiza tudo, entendeu? Tipo assim, é isso."), "Eu estou usando. Ele organiza tudo. É isso.")
        self.assertEqual(m("Número 1, né, atualizar a planilha"), "Número 1, atualizar a planilha")
        self.assertEqual(m("depois a gente a gente sobe no n8n"), "Depois a gente sobe no n8n") 
    def test_nao_toca(self):
        for t in ("Você entendeu o que eu disse?", "Qual o tipo de arquivo?", "Não, não vou.", "Já já eu mando.", "Sabe onde fica?", "Muito muito bom."):
            self.assertEqual(m(t), t)


class Trava(unittest.TestCase):
    def test_aceita_limpeza(self):
        self.assertTrue(p("então tipo assim quero mandar a proposta pro João né", "Quero mandar a proposta pro João.")[0])
    def test_aceita_correcao(self):
        self.assertTrue(p("marca às 3 ou melhor às 4 da tarde", "Marca às 4 da tarde.")[0])
    def test_recusa_resposta(self):
        self.assertFalse(p("qual é a capital da França", "A capital da França é Paris, uma cidade conhecida pela Torre Eiffel.")[0])
    def test_recusa_assistente(self):
        self.assertFalse(p("escreve um e-mail pro João", "Claro! Aqui está o e-mail pro João")[0])
    def test_recusa_numero_trocado(self):
        self.assertFalse(p("o boleto é de 300 reais", "O boleto é de 3000 reais.")[0])
    def test_recusa_numero_perdido(self):
        self.assertFalse(p("são 15 leads hoje de manhã no total", "São leads hoje de manhã no total.")[0])
    def test_recusa_corte(self):
        self.assertFalse(p("preciso que você abra o painel confira todos os leads de ontem e me mande o resumo por favor", "Abra o painel.")[0])
    def test_recusa_lista_alterada(self):
        self.assertFalse(p("1. Fazer o bolo\n2. Servir o bolo", "Fazer o bolo e servir o bolo.")[0])
    def test_pontuacao_depois_do_link(self):
        self.assertTrue(p("o link é https://a.com/x confere aí", "O link é https://a.com/x. Confere aí.")[0])
    def test_recusa_link_perdido(self):
        self.assertFalse(p("o link é https://a.com/x pode abrir", "O link pode abrir.")[0])


class SemServidor(unittest.TestCase):
    def test_cai_nas_regras(self):
        r = organizar("Número 1, faça um bolo, número 2, sirva o bolo.", porta=9, limite=1)
        self.assertEqual((r["texto"], r["origem"]), ("1. Faça um bolo\n2. Sirva o bolo", "lista"))
        r = organizar("Preciso mandar a proposta hoje, né? Depois eu vejo.", porta=9, limite=1)
        self.assertEqual((r["texto"], r["origem"]), ("Preciso mandar a proposta hoje. Depois eu vejo.", "regras"))
        self.assertTrue(r["motivo"])


if __name__ == "__main__":
    unittest.main()
