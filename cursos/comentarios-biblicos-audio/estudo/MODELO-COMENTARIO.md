---
tipo: metodo
atualizado: 2026-11-11
---

# Modelo do comentário de estudo

É como se escreve cada arquivo de `estudo/livros/`. Serve para os agentes e para quem for continuar o trabalho.

## Arquivos

- `livros/NN-livro.md`: visão geral do livro. Se o livro for dividido em partes, também traz a lista delas.
- `livros/NN-livro-CC-CC.md`: uma parte do livro, por capítulos. Exemplo: `45-romanos-08.md`.
- Use os nomes de `biblia.py`: o número com 2 dígitos e o slug sem acento.

## Cabeçalho

```yaml
---
tipo: comentario
atualizado: AAAA-MM-DD
livro: "Romanos"
trecho: "Romanos 8"            # ou "livro todo"
fontes: ["D. Martyn Lloyd-Jones", "João Calvino"]
---
```

## Estrutura de uma parte (por capítulo ou perícope)

```markdown
# Romanos 8: comentário de estudo

> Síntese para estudo feita a partir das transcrições do acervo; não é o livro dos autores.
> Confira no original antes de citar. Índice do livro: [[cursos/comentarios-biblicos-audio/estudo/indice-biblico/45-romanos]].

## Romanos 8.1-4: nenhuma condenação

**O texto.** O que a passagem diz, em 3 a 6 linhas, seguindo o argumento.

**O que os comentaristas destacam.**
- **Lloyd-Jones:** ideia central, em paráfrase, com o link da fonte e o minuto: ([sermão](https://youtu.be/ID?t=123)).
- **Calvino:** …
- Onde eles concordam e onde divergem. Diga se é ênfase diferente ou desacordo de verdade.

**Doutrina.** As verdades que saem do texto, com as ligações a outros textos (Rm 5 ↔ Ef 2 ↔ Gn 15.6).

**Aplicação.** Duas a cinco aplicações concretas (vida, igreja, oração, pregação), tiradas do que os autores aplicam.

**Para pregar.** Uma ideia central e um esboço de 3 pontos que sai do texto.

**Fontes.** Links para as transcrições: `[[caminho/do/arquivo|título curto]]`.
```

## Visão geral (`NN-livro.md`)

- Autor, data, destinatários e propósito.
- Estrutura e esboço.
- Temas principais.
- Cristo no livro.
- Como cada comentarista do acervo trata o livro.
- Ligações: outros livros e temas. Use links para `estudo/livros/...` e `estudo/temas/...`, mesmo que ainda não existam.
- Perguntas de estudo.
- Partes do livro, com link.

## Regras

- **Base no acervo.** Tudo vem das transcrições lidas. Cada afirmação de autor leva o link da fonte, com o minuto quando possível. As linhas de transcrição começam com `**[mm:ss](https://youtu.be/ID?t=N)**`: use esse link.
- **Conhecimento geral.** O que não vem do acervo (data, contexto histórico, outro autor) leva a marca _(nota geral)_ e é curto.
- **Paráfrase.** Escreva com as suas palavras. Citação literal só se for curta (até 2 linhas) e marcante. As obras têm direito autoral e o acervo é privado.
- **Erros de reconhecimento.** A transcrição é automática. Corrija nomes e termos óbvios sem comentar ("Calvino", não "Cal vino"). Se a frase ficou ambígua, não invente.
- **Densidade.** Precisa ser útil para estudar e preparar pregação, sem encher. Uma seção por perícope, não por versículo, salvo texto-chave.
- **Ligações.** Ligue os textos entre si (Gn 15.6 ↔ Rm 4 ↔ Gl 3), as obras (Spurgeon e Calvino no mesmo salmo) e os temas. É isso que transforma o acervo num cérebro.
- **Português.** Fontes em inglês são resumidas em português, com o termo original entre parênteses quando ajudar (_union with Christ_).
- **Arquivo novo** leva `tipo` e `atualizado`. Nome em minúsculo, sem acento.
