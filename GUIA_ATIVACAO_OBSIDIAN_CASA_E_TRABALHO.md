---
tipo: guia
dominio: infraestrutura-obsidian
dono: Marcos Paulo
status: ativo
atualizado: 2026-10-18
tags:
  - guia
  - obsidian
  - sync
  - git
  - multi-maquina
---

# 🚀 Guia de Ativação do Obsidian MP7 (Casa & Trabalho)

Este guia explica exatamente como conectar, visualizar e sincronizar o seu **Segundo Cérebro MP7** entre a máquina de **Casa (Windows)** e a máquina do **Trabalho (Mac)** usando o GitHub de forma 100% gratuita, segura e automática.

---

## 💡 Como o Obsidian Funciona na Prática

O Obsidian **não** guarda suas notas em uma nuvem proprietária trancada.  
Ele simplesmente lê uma pasta de arquivos de texto puro (`.md`) no seu computador. Essa pasta é chamada de **Vault (Cofre)**.

Como a pasta do seu cofre é um repositório Git privado no seu GitHub:
- Você tem versionamento histórico ilimitado.
- Você tem segurança total (só você acessa).
- Você pode editar tanto no Obsidian quanto por terminal, VS Code ou até direto pelo site do GitHub se precisar.

---

## 🏠 Passo 1: Abrindo Agora no Computador de Casa (Windows)

Você já tem todos os arquivos baixados e organizados na sua máquina!

1. Baixe e instale o **Obsidian** (se ainda não tiver): [obsidian.md](https://obsidian.md).
2. Abra o Obsidian.
3. Na tela inicial ("Open folder as vault" / "Abrir pasta como cofre"):
   - Clique no botão **"Open" (Abrir)** ao lado de *Open folder as vault*.
   - Navegue até a pasta:
     `C:\Users\marco\OneDrive\Desktop\Ia\cerebro-geral-mp7\Maestro`
   - Clique em **Selecionar Pasta**.
4. **Pronto!** O Obsidian vai carregar todo o seu ecossistema.
5. Clique na barra lateral esquerda no arquivo:
   👉 `00_DASHBOARD_MP7.md`
   *(Você verá todo o painel com links dinâmicos para o Leandro Ladeira, Raian Santos, Aulas do Obsidian e frentes de trabalho)*.

---

## 💼 Passo 2: Configurando no Computador do Trabalho (Mac)

Quando você for para o Mac no trabalho, você só precisa fazer isso **uma única vez**:

1. Abra o Terminal do Mac (`Cmd + Espaço` -> digite `Terminal` e aperte `Enter`).
2. Vá até a pasta onde você guarda seus projetos (exemplo):
   ```bash
   cd ~/Documents
   ```
3. Clone o seu repositório privado do GitHub:
   ```bash
   git clone https://github.com/marcospaulo-vss/cerebro-geral-mp7.git
   ```
   *(Se for o primeiro acesso no Mac, ele vai pedir para você autenticar na sua conta GitHub `marcospaulo-vss` / `marcospassmill@gmail.com`)*.

4. Abra o Obsidian no Mac:
   - Clique em **"Open folder as vault"** (Abrir pasta como cofre).
   - Escolha a pasta: `~/Documents/cerebro-geral-mp7/Maestro`.
5. Pronto! Todo o seu cérebro, notas, transcrições e dashboards estão no seu Mac.

---

## 🔄 Passo 3: Sincronização Automática Sem Abrir Terminal (Obsidian Git)

Para você nunca precisar ficar rodando comandos de `git commit` e `git push` manualmente no dia a dia, você pode ativar o plugin oficial da comunidade **Obsidian Git**:

### Como ativar:
1. Dentro do Obsidian (seja no Windows ou no Mac):
   - Vá em **Settings (Engrenagem no canto inferior esquerdo)**.
   - Clique em **Community plugins** (Plugins da comunidade).
   - Desative o *Restricted mode* (Modo restrito) clicando em **Turn on community plugins**.
   - Clique em **Browse** (Navegar).
   - Digite na busca: `Obsidian Git`.
   - Clique em **Install** e depois em **Enable**.

### Como configurar para automação total:
Nas opções do plugin *Obsidian Git* dentro do menu de configurações:
- **Vault backup interval (minutes):** Coloque `10` (ele salva e dá push no GitHub a cada 10 minutos automaticamente).
- **Auto Pull interval (minutes):** Coloque `10` (ele baixa atualizações do GitHub a cada 10 minutos).
- **Auto backup after file change:** Opcional (salva ao editar).
- **Auto pull on startup:** Deixe **Ligado** (toda vez que você abrir o Obsidian no trabalho ou em casa, ele já puxa o que você fez na outra máquina antes de você começar a escrever!).

> [!TIP]
> Com isso configurado, sua experiência é idêntica à do Obsidian Sync pago ($10/mês), só que com a segurança, controle e histórico profissional do seu próprio GitHub privado.

---

## 🛠️ Alternativa: Sincronização Manual Rápida por Terminal

Se você preferir rodar manualmente quando terminar de trabalhar em uma máquina:

**Para Enviar Atualizações (Push):**
```bash
git add .
git commit -m "docs: atualizacoes do dia"
git push origin main
```

**Para Receber Atualizações (Pull):**
```bash
git pull origin main
```

---

## 📂 Onde Encontrar Cada Coisa no Cofre

- **Dashboard Principal:** [[00_DASHBOARD_MP7]]
- **Célebre Leandro Ladeira:** [[cerebros_referencias/Leandro_Ladeira/PERFIL_E_FRAMEWORKS|Dossiê Ladeira]]
- **Célebre Raian Santos:** [[cerebros_referencias/Raian_Santos/PERFIL_E_FRAMEWORKS|Dossiê Raian]]
- **Curso e Metodologia Obsidian:** [[cerebros_referencias/Especialistas_Obsidian/GUIA_METODOLOGIA_OBSIDIAN|Guia Obsidian]] & [[cerebros_referencias/Especialistas_Obsidian/00_INDICE_DA_PLAYLIST|Índice 31 Aulas]]
- **Operação da Empresa:** [[comercial/CONTEXT]] & [[mensageria/CONTEXT]]
- **Histórico Completo da Criação:** [[historico_sessoes/HISTORICO_CONVERSA_OURO_MP7]]
