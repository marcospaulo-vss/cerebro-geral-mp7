---
tipo: fonte
atualizado: 2026-10-23
---

# Jev (TypeSafe AI): origem do material

Voltar para [[cerebros_referencias/Jev_TypeSafe/PERFIL_E_FRAMEWORKS]].

## O que foi coletado

| Lote | Pasta | Vídeos | Horas | Como |
| --- | --- | --- | --- | --- |
| Português | `cursos/jev-youtube/` | 20 (#J01 a #J20) | 7,4 h | busca "jev o que é" no YouTube, pedida pelo Marcos em 2026-10-23 |
| Internacional | `cursos/jev-youtube-gringo/` | 27 (#G01 a #G27) | 12,8 h | seleção entre 84 resultados de 7 buscas em inglês: as entrevistas do fundador, as explicações mais vistas, tutoriais e críticos |

- Transcrição: legenda do YouTube (manual ou automática) baixada com `yt-dlp`, uma língua por pedido, e limpa para Markdown. Custo zero, nenhum Whisper necessário. Worker: `processar_jev.py` e `processar_jev_gringo.py`; lista em `varredura.json`; estado em `progresso.json`.
- Leitura: os 20 vídeos em português foram lidos por mim na íntegra. Os 27 internacionais foram lidos na íntegra em quatro blocos paralelos, e as notas foram revisadas antes de entrar no cérebro.
- As legendas automáticas trocam nomes ("Jeff", "Jeev", "Javy" = Jev; "Diego" = Diogo Almeida; "Layla" = Laya). As notas usam a grafia certa.

## Confiabilidade das fontes

- **Fundador** (#G01 a #G06): melhor fonte sobre a tese e o que existe por dentro, mas tudo o que é número de adoção ou desempenho é autodeclarado.
- **Testes de criadores com números próprios** (#J08, #J11, #J12, #J16, #G22, #G23, #G27): os mais úteis para decidir. Amostras pequenas, mas reproduzíveis.
- **Checagem de fatos** (#G26) e críticos (#J07, #J15, #G21, #G24, #G25): servem de contrapeso ao hype.
- **Vídeos com venda de curso ou comunidade**: muitos. As propagandas foram ignoradas nas notas.

## Fora daqui

A documentação oficial (console.typesafe.ai e o blog da TypeSafe) não foi lida diretamente. Antes de implantar, confira nela os nomes exatos dos campos da API, os limites atuais e o preço.
