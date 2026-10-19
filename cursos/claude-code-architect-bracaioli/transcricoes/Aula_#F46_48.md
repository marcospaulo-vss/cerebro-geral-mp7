---
tipo: transcricao-aula
curso: Claude Code Architect
especialista: Bruno Bracaioli
modulo: "08. Módulo 4 - Arquitetura de Software, Stacks e Projetos que iremos construir"
tag: "#F46"
message_id: 48
duracao_minutos: 2.4
tamanho_mb: 25.08
atualizado: 2026-10-19
---

# #F46 04. Hooks Controle Determinístico do Claude Code

- **Curso:** [[cursos/claude-code-architect-bracaioli/CURSO|Claude Code Architect (Bruno Bracaioli)]]
- **Módulo:** `08. Módulo 4 - Arquitetura de Software, Stacks e Projetos que iremos construir`
- **Duração:** `2.4 min` | **Tamanho do Arquivo Original:** `25.08 MB`
- **Cérebro de Referência:** [[cerebros_referencias/Bruno_Bracaioli/PERFIL_E_FRAMEWORKS|Dossiê Bruno Bracaioli]]
- **Voltar ao Índice:** [[cursos/claude-code-architect-bracaioli/00_INDICE_CLAUDE_CODE_ARCHITECT|Índice de Aulas]]

---

## ⏱️ Transcrição Detalhada com Carimbos de Tempo

[00:00 - 00:26] Fala, pessoal! Fala, pessoal! Bem-vindos a mais uma aula aqui do nosso treinamento e dessa vez vamos falar sobre os hooks, que são eventos que viram comandos. Na verdade, são ações que são ativadas por eventos. Então, você tem dois chips, tem o pre-to-use e o post-to-use, tá? Significa que são ações que são executadas antes do cloud fazer alguma coisa ou depois do cloud fazer alguma coisa.
[00:26 - 00:55] Então, por exemplo, você pode colocar um hook que vai bloquear o acesso do cloud ao env caso ele tente. Então, é um hook que vai bloquear essa ação. Você pode também fazer um hook de post-to-use que executa uma verificação de segurança, uma verificação ali de gramática, de formato, enfim, do código para saber se está tudo certo também antes de testar.
[00:55 - 01:18] Você pode criar um hook que vai verificar depois do cloud ativo de fazer alguma edição se é necessário atualizar a documentação. Então, lembra que a gente, eu bato muito nessa tecla de doc as code, que é você criar a documentação e deixar atualizado para que você depois possa ter um código ali baseado na documentação, baseado nas instruções do spec.
[01:18 - 01:28] Então, sempre é um hook que vai simplesmente lembrar o cloud, caso você esqueça, é de atualizar essa documentação, verificar se precisa atualizar alguma coisa.
[01:28 - 01:43] Enfim, você pode, qualquer tipo de ação que você quer que seja executada de forma automática sempre, você pode criar um hook de post-to-use ou pré-to-use.
[01:43 - 02:00] E, para você configurar o hook, você tem que colocar ele tanto no JSON, ou, perdão, no settings.json, quanto também você pode criar hooks ali personalizados, como algum script, algum comando ali, um JavaScript, se você quiser, ou um comando, um script de SH.
[02:01 - 02:10] JavaScript é quando você quer alguma coisa um pouco mais complexa, e o .sh é quando você quer que seja algo mais simples ali, que é um comando mais breve.
[02:11 - 02:22] E, depois de criar esse hook, você tem que também referenciar ele lá no settings.json, que é assim que você consegue fazer essa configuração da forma funcional e correta.
[02:22 - 02:24] Então, é isso, espero que tenham gostado, fiquem com Deus e até a próxima.

---

## 📄 Transcrição Integral Contínua

Fala, pessoal! Fala, pessoal! Bem-vindos a mais uma aula aqui do nosso treinamento e dessa vez vamos falar sobre os hooks, que são eventos que viram comandos. Na verdade, são ações que são ativadas por eventos. Então, você tem dois chips, tem o pre-to-use e o post-to-use, tá? Significa que são ações que são executadas antes do cloud fazer alguma coisa ou depois do cloud fazer alguma coisa.
Então, por exemplo, você pode colocar um hook que vai bloquear o acesso do cloud ao env caso ele tente. Então, é um hook que vai bloquear essa ação. Você pode também fazer um hook de post-to-use que executa uma verificação de segurança, uma verificação ali de gramática, de formato, enfim, do código para saber se está tudo certo também antes de testar.
Você pode criar um hook que vai verificar depois do cloud ativo de fazer alguma edição se é necessário atualizar a documentação. Então, lembra que a gente, eu bato muito nessa tecla de doc as code, que é você criar a documentação e deixar atualizado para que você depois possa ter um código ali baseado na documentação, baseado nas instruções do spec.
Então, sempre é um hook que vai simplesmente lembrar o cloud, caso você esqueça, é de atualizar essa documentação, verificar se precisa atualizar alguma coisa.
Enfim, você pode, qualquer tipo de ação que você quer que seja executada de forma automática sempre, você pode criar um hook de post-to-use ou pré-to-use.
E, para você configurar o hook, você tem que colocar ele tanto no JSON, ou, perdão, no settings.json, quanto também você pode criar hooks ali personalizados, como algum script, algum comando ali, um JavaScript, se você quiser, ou um comando, um script de SH.
JavaScript é quando você quer alguma coisa um pouco mais complexa, e o .sh é quando você quer que seja algo mais simples ali, que é um comando mais breve.
E, depois de criar esse hook, você tem que também referenciar ele lá no settings.json, que é assim que você consegue fazer essa configuração da forma funcional e correta.
Então, é isso, espero que tenham gostado, fiquem com Deus e até a próxima.
