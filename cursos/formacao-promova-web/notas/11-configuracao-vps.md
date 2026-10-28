---
tipo: nota-de-curso
curso: Formação Promova Web (Luiz Eduardo)
faixa: "#F001 a #F039"
atualizado: 2026-10-28
---
# Notas 11: Configuração da VPS (aulas #F001 a #F039)

Volta para o [[cursos/formacao-promova-web/CURSO|curso]].

## 1. Resumo da faixa

Módulo "01. Configuração da VPS" do nível 1 (DevOps/Docker). São 39 aulas curtas, todas de painel, sem instalar nada dentro do Linux. Cobre:

- **Hetzner (#F001–#F013):** conta, projeto, recursos alocados antes da máquina (IP primário, rede privada, Placement Group), criação do `manager01` e do `bancodedados01`, senha temporária, painel, backup, snapshot, upgrade/downgrade, rebuild e delete.
- **DigitalOcean (#F014–#F025):** os mesmos passos (projeto, IP reservado/flutuante, VPC padrão, droplets, backup diário, snapshot, resize, rebuild, destroy).
- **Firewall (#F026–#F030):** firewall de borda (Edge Firewall) no painel do provedor, não dentro da VPS, e a "colinha" de portas do Docker Swarm.
- **Acesso SSH (#F031–#F039):** Termius (identidades, hosts, SFTP), console web da Hetzner e da DigitalOcean, `ssh` nativo no macOS e no Windows 10/11.

A arquitetura padrão do curso tem **duas máquinas desde o início**: `manager01` para as aplicações (n8n, Chatwoot, Mautic, Typebot, Evolution) e `bancodedados01` para Postgres, MySQL e Redis. As duas ficam na mesma região dos EUA, em Debian 12 x86, com backup ligado, IPv4 apenas e rede privada.

**O que NÃO está nesta faixa:** UFW, `ssh-keygen`, chaves SSH, `sshd_config`, `apt update`, criar usuário que não seja root e trocar a porta do SSH. Ele deixa de propósito: o firewall é o do provedor (Edge), não o UFW, e chaves e pareamento ficam "para o nível 2". O acesso aqui é sempre `root` com senha.

## 2. Aula a aula

### #F001 — Visão geral da Hetzner Cloud
- **O que ensina / decisão:** a Hetzner (empresa alemã) é a primeira escolha por **preço**. Ela é rigorosa no cadastro por causa da GDPR e do combate a spam: pede documento e termos, e a conta pode **não ser aprovada**.
- **Recado de postura:** cadastre-se com e-mail profissional, site, CNPJ e termos publicados, e ligue o **2FA** na conta. Se o provedor recusa você, isso é sinal de presença amadora.
- **Tipos de CPU:** a compartilhada divide os núcleos do rack com outros clientes (é o modo mais comum). A dedicada dá núcleo inteiro e desempenho muito maior.
- **Recomendação de máquina (preços da gravação):** o mínimo para começar é a compartilhada de 2 vCPU e 4 GB (~6 €). A melhor para começar bem é a dedicada de 2 vCPU, 8 GB e 80 GB (~14 €, "menos de R$ 100/mês"). A de 1 vCPU e 2 GB (4,50 €) existe, mas ele não indica.

### #F002 — Primeiros passos na Hetzner
- **O que ensina / decisão:** antes de criar a VPS, **aloque os recursos** dentro de um **projeto** (um projeto por cliente ou departamento; ele cria "Curso Docker").
- **Passo a passo:**
  1. Crie o projeto.
  2. Em *Servers > Primary IPs*, crie o IP: localização **Ashburn (US East)**, tipo **IPv4** (nunca IPv6), nome `manager01`.
  3. Em *Networks > Create Network*, nome `rede-cursodocker`, zona **US East**.
  4. Em *Servers > Placement Groups*, crie `placement-cursodocker`.
- **Por que alocar o IP:** IP carrega histórico (blacklist de e-mail, bloqueio no Cloudflare por raspagem ou bot). Com o IP preso na conta, você o reaproveita entre clientes e o mantém "limpo". Só o **manager** precisa de IP alocado.
- **Rede privada:** é uma sub-rede só sua dentro da Hetzner. As aplicações conversam por ela, o que melhora segurança e desempenho.
- **Placement Group:** espalha as VPS em racks físicos diferentes. Se um rack entra em manutenção, só uma máquina cai. Segundo ele, só a Hetzner oferece isso.
- **Padrão de nome:** `<recurso>-<projeto>` (rede-cursodocker, placement-cursodocker).
- **Conceito Swarm:** o *manager* é obrigatório (é a primeira máquina) e os *workers* são opcionais.
- Ele indica um "curso completo de Hetzner" no YouTube do canal. O link não aparece na transcrição.

### #F003 — Criando uma VPS na Hetzner
- **Passo a passo (tela *Add Server*):**
  - **Localização:** Ashburn (EUA). Alemanha e Helsinque têm latência alta, e não há São Paulo.
  - **Imagem:** **Debian 12** (o 11 também serve). O curso todo é em Debian, escolhido pela estabilidade.
  - **Tipo:** **x86**. Evite ARM64, porque muita aplicação ainda não suporta. Mínimo de 4 GB de RAM. Exemplo da tela: compartilhada de 3 vCPU, 4 GB e 80 GB por 7,05 €. Ele "pegaria" a de 4 vCPU e 8 GB.
  - **Networking:** marque o **Primary IP alocado**. Sem isso a VPS recebe um IP aleatório.
  - **Desmarque o IPv6.** Use só IPv4 entre sistemas, porque IPv6 traz incompatibilidades.
  - **Rede privada:** ligada, apontando para a rede criada.
  - **Chave SSH:** não coloca. Ele não confia em guardar chave no painel do provedor.
  - **Volume:** não usa (só no nível 2). **Firewall:** fica para depois, no módulo próprio.
  - **Backup:** **sempre ligado** (+20% do preço; na tela, 1,41 €).
  - **Placement group:** o criado. Sem labels e sem cloud-config.
  - **Nome:** `manager01`, no formato papel + número com 2 dígitos, sempre com o zero à esquerda. Não deixe o nome aleatório do painel: esse nome aparece no Docker e é usado para fixar serviços em máquinas.
  - **Create & Buy now.** Sobe em cerca de 1 minuto (o ícone para de girar). Em *Overview* aparecem o IP público (o alocado) e o IP interno da rede privada.

### #F004 — Configurando a senha da VPS na Hetzner
- A Hetzner manda por **e-mail** o IP, o usuário `root` e uma **senha temporária**. Se a conta está no e-mail do cliente, peça para ele encaminhar.
- **Primeiro acesso:**
  ```bash
  ssh root@<IP_DA_VPS>
  # pergunta se confia no host -> digitar: yes
  # cola a senha temporária
  # "You are required to change your password immediately"
  # digita a senha atual (temporária) de novo, depois a nova senha 2x
  ```
- Se não aparecer erro, você está dentro (`root@manager01`). A senha do e-mail deixa de valer.
- **Aviso:** guarde a senha definitiva num gerenciador. Ele usa e indica o 1Password. Evernote e similares servem "como último caso, menos seguro".

### #F005 — Configurando uma VPS para banco de dados
- **Decisão:** **separe o banco da aplicação desde o primeiro projeto.** Para ele isso é "o mínimo", não escalabilidade. Os sistemas são "expansivos": banco, imagens e logs crescem, e na mesma máquina tudo disputa o disco e a CPU. O banco precisa ter prioridade de processamento.
- **Passo a passo:** é a mesma tela, com estas diferenças: **sem IP alocado** (só o manager tem), mesma região Ashburn, Debian 12, compartilhada de 3 vCPU e 4 GB, sem IPv6, **rede privada (não pule)**, backup **obrigatório** (no banco "não tem conversa"), mesmo placement group e nome `bancodedados01`.
- Máquina menor também serve, mas o upgrade vai chegar mais cedo.

### #F006 — Visão geral da VPS da Hetzner
- **Abas:** *Overview* (CPU, RAM, disco, tráfego, preço), *Graphs* (uso em tempo real), *Backups/Snapshots*, *Load Balancer* (desnecessário, porque o Swarm já tem balanceamento interno), *Networking* (IP, rDNS, IP interno), *Firewalls*, *Volumes*, *Power*, *Rescue*, *Rescale*, *Rebuild* e *Delete*.
- **Power, a regra mais importante:** use **Shutdown**, que manda o sinal **ACPI** de desligamento limpo. O Linux avisa o Docker, o Docker para cada serviço, e o Postgres, Redis e n8n terminam a escrita e fecham as conexões. **Evite Power Off e Reset**, que equivalem a puxar a tomada e **corrompem o banco**.
- **Rescue:** liga a máquina em modo de recuperação quando ela não sobe. Também permite **resetar a senha do root**: reinicia e gera uma senha nova.
- **Rebuild** formata a máquina. **Delete** apaga.

### #F007 — Configurando backup na Hetzner
- O backup é **diário e automático**, guarda os **últimos 7** e custa um **valor fixo de 20%** do preço da VPS, não importa quantos backups existam. Roda de madrugada, no fuso da Alemanha (entre 0h e 5h).
- **Passo a passo:** aba *Backups > Enable backups* (aceite o aviso dos +20%). O botão **Run manual backup** cria um backup na hora.
- **Pegadinha:** o backup manual **ocupa uma das 7 vagas e apaga o mais antigo**. Apertar 7 vezes deixa você com 7 cópias quase iguais. Ele só usa o manual quando a máquina ainda não tem nenhum backup.

### #F008 — Restaurando backup na Hetzner
- Nos três pontinhos de cada backup há quatro opções:
  - **Label:** tag chave-valor (ele não usa).
  - **Rebuild:** restaura na **mesma** VPS, apaga tudo o que está nela e gera **nova senha por e-mail**.
  - **Create new server:** cria uma máquina nova a partir do backup (útil para testes).
  - **Convert to snapshot.**
- Na maioria dos casos o caminho é o Rebuild na mesma máquina.

### #F009 — Configurando snapshot na Hetzner
- **Backup x snapshot:** o backup é automático, diário, guarda 7 e tem custo fixo. O snapshot é **manual** (ou por API), uma "foto" do momento, **cobrado por GB** (0,011 €/GB/mês na tela), em quantidade ilimitada.
- **Uso:** antes de **qualquer atualização** (n8n, Mautic, Chatwoot):
  1. Desligue com Shutdown.
  2. Tire o snapshot (a Hetzner recomenda máquina desligada; o backup é feito a quente).
  3. Ligue e atualize.
  4. Se der certo, espere de uma hora a um dia, teste e **apague o snapshot**.
  5. Se der errado, restaure o snapshot.
- O snapshot cobre o intervalo que o backup não cobre: entre o backup da meia-noite e o momento da atualização.

### #F010 — Restaurando snapshot na Hetzner
- **Opções:**
  - **Descrição:** por exemplo, "n8n 1.50".
  - **Labels.**
  - **Rebuild** na mesma VPS (nova senha por e-mail).
  - **Create new server.**
  - **Transfer to project:** ele desaconselha, porque reinstalar a máquina e o Docker é rápido.
  - **Enable protection.**
- **Ponto-chave:** apagar a VPS **apaga todos os backups**. O snapshot **protegido** sobrevive à exclusão da VPS e é a rede de segurança contra apagar a máquina errada.

### #F011 — Upgrade da VPS na Hetzner
- **Rescale:** a opção **"CPU and RAM only"** vem marcada por padrão. Ela mantém o disco e **permite fazer downgrade depois**. Se você desmarca e aumenta o disco, **nunca mais consegue fazer downgrade** daquela VPS.
- **Estratégia de lançamento:** rode uma máquina modesta no dia a dia. Antes do evento (ex.: domingo de manhã), faça o upgrade, por exemplo de compartilhada para **dedicada**, que dá um salto grande de desempenho. Depois do evento, faça o downgrade. A cobrança é proporcional. Exemplo da tela: 16 vCPU e 32 GB por cerca de 54 € por 1 a 3 dias.
- **Upgrade de disco**, quando o banco encheu: desmarque a opção. Exemplo: de 80 para 160 GB, de cerca de 7 € para cerca de 13 €.
- **Passo a passo:** *Power > Shutdown*, depois *Rescale*, escolha o plano e confirme. **Leva de 5 a 10 minutos fora do ar.** Faça em horário planejado, nunca no meio de um lançamento.

### #F012 — Formatando uma VPS na Hetzner
- O **Rebuild** troca o disco por uma imagem limpa (Debian 11 ou 12; não use o 10) e **apaga todos os dados**. Mantém o IP, o IP interno e o resto da configuração.
- Serve para **estudo e testes**. Ele recomenda fazer o curso de Docker umas **3 vezes** antes de ir para produção. Não é ferramenta de produção.

### #F013 — Apagando VPS na Hetzner
- **Delete** é irreversível. Apaga também os **backups**; só os snapshots **protegidos** ficam.
- O painel pergunta se você quer apagar também os IPs associados. Para não perder o IP alocado do manager, não marque. Depois você digita o nome da máquina para confirmar.
- **Confira o nome da máquina** antes de apagar. O suporte não restaura nada.
- É usado no nível 2 para remover máquinas temporárias de escala.

### #F014 — Visão geral da DigitalOcean
- A DigitalOcean é a **alternativa sem aprovação**: você paga uma recarga inicial (5 a 10 dólares) e já usa. A qualidade é igual à da Hetzner, o painel é bonito, mas cobra em **dólar** e sai mais caro.
- **Preços da gravação:** droplets a partir de 4 US$. A máquina de 1 vCPU, 2 GB e 50 GB custa 12 US$ (cerca de R$ 70), e na Hetzner esse valor compra o dobro de máquina.
- **Ordem recomendada:** tente a Hetzner. Se não aprovar, vá para a DigitalOcean.

### #F015 — Primeiros passos na DigitalOcean
- **Projeto:** "Curso Docker", tipo *Web Application*.
- **Diferenças para a Hetzner:**
  - **Não há Placement Group.**
  - A rede privada (**VPC**) já vem criada por região, e criar uma VPC manualmente exige conhecimento de rede. Ele usa a padrão.
  - O IP alocável é o **Reserved IP**, que funciona como **IP flutuante**: só de entrada, e somado ao IP primário, que não pode ser escolhido. A máquina fica com 3 IPs: primário, privado e reservado.
- **Passo a passo:** *Networking > Reserved IPs*, datacenter **NYC3** (o preferido dele) e o projeto. O IP fica sem droplet até ser associado. Não é obrigatório, mas é boa prática (quarentena de IP).

### #F016 — Configurando uma VPS (droplet) na DigitalOcean
- **Create Droplet:**
  - **Região:** a mesma do Reserved IP (NYC3).
  - **Imagem:** **Debian 12**.
  - **CPU:** compartilhada (*Regular* com SSD, ou *Premium Intel/AMD* com **NVMe**, mais rápido e mais caro) ou dedicada.
  - **Mínimo dele:** Regular de 2 GB e 1 vCPU (12 US$), ou NVMe de 2 GB e 1 vCPU (16 US$). 1 GB é pouco.
  - **Backup:** escolha **diário**, não semanal (com o semanal você perde até uma semana). Custa **30%** do droplet, contra 20% na Hetzner. A **janela de horário** é configurável em UTC: 0–4 UTC dá 21h–1h no Brasil, e 4–8 UTC dá 1h–5h.
  - **Senha:** defina uma **senha definitiva já no painel**. Não há e-mail com senha temporária.
  - **Monitoring:** ligue (é grátis e manda alertas de disco e CPU).
  - **Nome:** `manager01`. Escolha o projeto e clique em **Create Droplet**.
- **Depois de criado:** no droplet, vá em *Networking > Reserved IP > Enable now* e associe ao `manager01`. Ele fica com IPv4 primário, IP privado e IP reservado.

### #F017 — VPS de banco de dados na DigitalOcean
- Mesma lógica de duas máquinas.
- **Configuração:** sem Reserved IP, **mesmo datacenter (NYC3)**, Debian 12, compartilhada. Para o banco, **NVMe vale a pena**, porque ele lê e escreve muito em disco. Backup **diário** com janela, senha definitiva, métricas e nome `bancodedados01`.
- **Diferença:** na DigitalOcean, estar na mesma região já coloca as máquinas na mesma rede interna. Na Hetzner é preciso criar a rede e marcá-la explicitamente.

### #F018 — Visão geral do droplet na DigitalOcean
- *Graphs* traz CPU, load, **memória e disco** (I/O), rede, de 6 h a 14 dias, sem custo. Segundo ele, é melhor que o da Hetzner, que só mostra CPU.
- *Access* abre o console web, que ele não recomenda para o dia a dia. Também oferece **Recovery console**, que sobe em modo de segurança e permite **resetar a senha**.
- **Power:** use **Turn off**, que tenta um *graceful shutdown* via ACPI (Linux, depois Docker, depois cada serviço). Evite **Power cycle**, que é hard reset e corrompe Postgres, MySQL, Redis, MongoDB e RabbitMQ. O Turn off demora mais em máquina cheia, e isso é bom.
- **Outras abas:** Volumes, Resize, Networking (inclui os firewalls aplicados), Backups, Snapshots, Kernel, History (log de ações), Destroy e Recovery.

### #F019 — Configurando backup na DigitalOcean
- Backup "não é negociável": entra no custo do serviço e é repassado ao cliente.
- **Passo a passo:** aba *Backups*. É possível ativar ou desativar (para desativar, digite o nome do droplet). *Settings* muda a janela e a frequência (semanal ou diária).
- **Limitação:** **não há backup manual**. A máquina recém-criada fica sem backup até a primeira janela. Na Hetzner existe o botão de backup manual.

### #F020 — Restaurando backup na DigitalOcean
- A lista aparece em ordem invertida: o **primeiro é o mais antigo**.
- **Em *More*:**
  - **Convert to snapshot.**
  - **Create droplet:** máquina nova, com **IP e senha novos**.
  - **Restore:** na mesma máquina, mantém IP, rede e região e substitui todos os dados do disco.
- Não mostra o tamanho do backup e não migra backup entre projetos.

### #F021 — Configurando snapshots na DigitalOcean
- Mesma ideia da Hetzner: **desligue antes** e use *Take Snapshot*, que faz cópia inteira do disco.
- Custa **0,06 US$ por GB por mês**. O backup custa 30% fixo.
- Use antes de upgrade ou mudança e apague depois. Assim a perda máxima é de minutos, não de um dia.

### #F022 — Restaurando snapshots na DigitalOcean
- **Opções:**
  - Renomear.
  - **Create droplet:** IP e senha novos.
  - **Add to region:** copia o snapshot para outra região. Ele sugere usar como failover, por exemplo uma cópia semanal na Europa.
  - Transferir de projeto.
  - **Restore:** na mesma máquina, mantém o IP e zera os dados.
  - Apagar.
- Exemplo: backup à 1h e atualização às 20h que deu errado. Sem snapshot, você perde o dia inteiro.

### #F023 — Upgrade (resize) na DigitalOcean
- Em *Resize* há duas opções. **CPU and RAM only** permite upgrade e downgrade. **CPU, Disk and RAM** só permite upgrade, sem volta. É o padrão da indústria.
- **Passo a passo:** **desligue** a máquina (o botão só habilita desligado), escolha o plano e clique em **Resize**.
- Conte com pelo menos uns 5 minutos fora do ar. Combine com o cliente e faça de noite ou no fim de semana.

### #F024 — Formatando um droplet na DigitalOcean
- **Destroy > Rebuild Droplet:** escolha uma imagem base (Debian 10/11/12) **ou um snapshot**.
- Com imagem base, formata tudo e mantém o IP. Use com cuidado. Ele recomenda refazer o curso mais de uma vez.

### #F025 — Excluindo um droplet na DigitalOcean
- **Destroy this Droplet** apaga a máquina **e os backups**. **Os snapshots ficam**, e dá para recriar a máquina a partir deles.
- Faz parte da rotina de escalar o Swarm com máquinas temporárias, mas é botão vermelho: atenção total.

### #F026 — Visão geral do firewall
- Toda VPS vem com as **portas abertas**. Exemplos: 22 (SSH), 80 e 443 (sites).
- **Firewall:** fecha tudo e só libera o necessário, para quem é necessário. Exemplo: o SSH só para o IP de casa, e quem tiver usuário e senha mas outro IP não entra.
- **Crítica a instaladores e scripts do YouTube** que deixam tudo exposto, o que leva a invasão, vazamento e processo.
- O módulo é tecnicamente "opcional", mas ele pede que ninguém pule. Recomenda assistir tudo antes de aplicar e tirar dúvidas no Discord.

### #F027 — Visão geral do Edge Firewall
- **Firewall tradicional (dentro da VPS):** gasta CPU e RAM da sua máquina para barrar milhões de requisições de bot.
- **Edge Firewall (no provedor):** bloqueia **antes** de chegar na VPS, e o custo de aguentar o ataque é do provedor. **O curso não instala firewall dentro da VPS.**
- **É um dos motivos para não indicar a Contabo:** segundo ele, ela não tem firewall de borda (verificar se ainda vale).

### #F028 — Configurando firewall na DigitalOcean
- **Onde fica:** *Networking > Firewalls > Create Firewall*. Dá para ter **vários conjuntos de regra** (ex.: "fechado", "semiaberto", "manutenção") e trocar qual está aplicado.
- **Regra base:** com firewall aplicado, **tudo fica fechado** e você só cria exceções. A DigitalOcean já traz a regra 22 aberta para *All IPv4/All IPv6*. **Remova esse "All".**
- **Passo a passo (exemplo "cursodocker-fechado"):**
  1. **SSH (22/TCP):** só o seu IP (descubra em um site como meuip.com.br) e os IPs do manager e do banco.
  2. **HTTP (80) e HTTPS (443):** All IPv4 e All IPv6.
  3. **Custom:** por exemplo, Postgres 5432/TCP só com os IPs das VPS e, se quiser acessar de casa, o seu.
  4. Crie e adicione os droplets: digite o nome e eles aparecem.
- **Conferência:** no droplet, a aba *Networking* lista os firewalls aplicados.

### #F029 — Configurando firewall na Hetzner Cloud
- **Onde fica:** *Firewalls* na barra lateral, por projeto, e pode haver vários.
- **Regras padrão que vêm prontas:** ICMP (ping) e 22 abertos para o mundo. **Remova o ping** e **restrinja a 22**. Para apagar os "Any" do campo, use espaço/backspace.
- **Passo a passo:**
  1. 22/TCP: IPs das duas VPS e o seu IP.
  2. 80 e 443: Any IPv4 e Any IPv6.
  3. Outras portas conforme a colinha (ex.: 5432 só para as VPS e o seu IP).
  4. Sem regras de saída (*outbound*).
  5. Em *Apply to > Server*, escolha as máquinas.
  6. Dê o nome `cursodocker-fechado` e clique em *Create Firewall*. Espere o status "Fully applied".
- **Também dá para aplicar pela VPS**, na aba *Firewalls*. A partir daqui ele grava o resto do curso só na Hetzner.

### #F030 — Lista de portas para configurar o firewall ("colinha")

| Porta | Protocolo | Serviço | Quem pode acessar |
| ----- | --------- | ------- | ----------------- |
| 80 | TCP | HTTP | Todo mundo (IPv4 e IPv6) |
| 443 | TCP | HTTPS | Todo mundo (IPv4 e IPv6) |
| 22 | TCP | SSH | IPs de todas as VPS + o seu IP (sem o seu IP você não entra por SSH) |
| 2377 | TCP | Docker Swarm (gestão do cluster) | Só os IPs das VPS do Swarm |
| 2376 | TCP | Docker daemon (TLS) | Só os IPs das VPS do Swarm |
| 7946 | TCP e UDP | Swarm (descoberta entre nós) | Só os IPs das VPS do Swarm |
| 4789 | UDP | Swarm (rede overlay) | Só os IPs das VPS do Swarm |
| 3306 | TCP | MySQL | IPs das VPS + o seu IP, se for acessar o banco |
| 5432 | TCP | Postgres | IPs das VPS + o seu IP, se for acessar |
| 5672 | TCP | RabbitMQ | IPs das VPS + o seu IP, se for acessar |
| 6379 | TCP | Redis | IPs das VPS + o seu IP, se for acessar |
| 27017 | TCP | MongoDB | IPs das VPS + o seu IP, se for acessar |
| 9001 | TCP | Portainer (agent) | Só os IPs das VPS |
| 9443 | TCP | Portainer (HTTPS) | Só os IPs das VPS |

- A transcrição diz "7943 TCP, 7946 UDP": entendi como 7946 TCP e UDP, que é o padrão do Swarm (transcrição incerta). O 4789 aparece sem protocolo; no Swarm ele é UDP. O "5A32" é o 5432.
- Em manutenção, você abre a porta ou acrescenta o seu IP à regra.

### #F031 — Visão geral do Termius
- O SSH é usado no setup inicial, em emergências (quando o Portainer está fora) e em manutenção.
- O **Termius** é o cliente SSH recomendado. Tem versão grátis (a usada no módulo) para Mac, Windows, Linux, iOS e Android.
- **A versão paga sincroniza servidores e senhas entre dispositivos e com a equipe.** É o argumento dele de mobilidade: atende de qualquer lugar sem caçar IP.
- **Dica de preço:** assine pelo celular. Na gravação, cerca de R$ 15/mês no Android, contra cerca de R$ 50/mês pela web. Para ele, é "obrigatório" para quem vai gerir VPS.

### #F032 — Configurações gerais do Termius
- Na engrenagem: faça login numa conta grátis, ligue **Autocomplete** em *Terminal* (é beta, mas vale) e mude o tema para **automático ou escuro** (o padrão é claro).
- A interface é igual em todos os sistemas.

### #F033 — Cadastrando senhas no Termius
- **Keychain > Key > New Identity:**
  - Nome, por exemplo "senha manager hetzner".
  - Usuário `root`.
  - **+ Password** e a senha do servidor.
- **Uma identidade por servidor.** Ele usou a mesma senha em todos só para a aula e não recomenda isso.
- Chaves SSH e pareamento ficam para o nível 2.
- Com assinatura, o cofre vai para a nuvem e sobrevive a celular perdido ou Mac queimado.

### #F034 — Configurando acesso SSH de uma VPS (Termius)
- **New Host:**
  - IP ou hostname: copie do painel.
  - Label: `manager01-hetzner`.
  - **Tags** para filtrar, por exemplo `hetzner`, `managers`, `cursodocker`.
  - Porta 22.
  - Em *Credentials*, escolha a identidade criada.
- Para conectar, dê dois cliques. Aceite o fingerprint (*Add and continue*). Ele detecta que é Debian.
- **Recursos:** troca de cor por host e **snippets** (comandos salvos).
- Pré-requisito: o seu IP liberado na porta 22 do firewall.

### #F035 — Configurando acesso SFTP de uma VPS (Termius)
- Barra lateral **SFTP**: à esquerda ficam os arquivos locais. À direita, escolha o host com dois cliques e navegue pelo servidor.
- **Arraste** o arquivo de um lado para o outro para enviar ou baixar.
- **Usos:** stacks, scripts, baixar backup, arquivos de WordPress.
- Para encerrar: *Actions > Close*.

### #F036 — Acesso SSH via web na Hetzner
- Na VPS, ícone **Console** no topo: login com usuário e senha.
- **Ruim:** **colar comandos troca caracteres**, o que quebra os comandos do instalador Promovaweb. **Use só em emergência.**
- A aula começa com "antes de mostrar o Termius", então pode ter sido gravada antes da #F031 (transcrição incerta quanto à ordem).

### #F037 — Acesso SSH via web na DigitalOcean
- *Access > Launch Droplet Console* (usuário root): já **entra logado** e cola bem. É melhor que o da Hetzner.
- **Pegadinha:** com o firewall ativo, **o console não conecta, mesmo com o seu IP liberado**. Ele supõe que é um proxy da DigitalOcean.
- **Contorno:**
  1. Edite a regra 22 para *All IPv4/All IPv6*.
  2. Use o console.
  3. **Volte a restringir a 22** assim que terminar.
- Na Hetzner o console web funciona com o firewall ativo.

### #F038 — Acesso SSH via macOS
- Abra o Terminal (todo Mac tem um, Intel ou série M):
  ```bash
  ssh root@<IP_DA_VPS>
  # 1º acesso: "authenticity of host ... can't be established" -> digitar yes (palavra inteira)
  # o host vai para ~/.ssh/known_hosts
  # depois digita a senha
  ```
- Só funciona do IP liberado na porta 22 do firewall.

### #F039 — Acesso SSH via Windows 10 ou 11
- Instale o **Windows Terminal** (Microsoft Store, gratuito).
- Se o comando `ssh` não existir, procure "opcional" e vá em **Recursos opcionais > Exibir recursos**. Busque "SSH" e marque **Cliente OpenSSH** (ele marca também o Servidor OpenSSH; para só conectar, basta o Cliente).
- **Depois é igual ao Mac:**
  ```powershell
  ssh root@<IP_DA_VPS>
  # yes -> senha
  ```
- A frase dele sobre quem precisa dessa etapa é confusa: "no Windows 11 não precisa… mas no 10 ou no 11 que não seja o Pro, vocês vão ter que fazer" (transcrição incerta). Na dúvida, confira se o `ssh` responde no terminal.

## 3. Checklist para subir uma VPS do zero

1. Crie a conta no provedor com **e-mail profissional**, mande os documentos (Hetzner) e **ligue o 2FA**. Se a Hetzner recusar, use a DigitalOcean.
2. Crie um **projeto** por cliente ou área.
3. **Aloque os recursos antes da máquina.**
   - Hetzner: Primary IP IPv4 em Ashburn (`manager01`), Network em US East (`rede-<projeto>`) e Placement Group (`placement-<projeto>`).
   - DigitalOcean: Reserved IP em NYC3 (a VPC já existe).
4. **Crie o `manager01`.**
   - Configuração: região dos EUA, **Debian 12**, **x86**, pelo menos 2 vCPU e 4 GB (Hetzner) ou 2 GB (DigitalOcean), IP alocado, **IPv6 desmarcado**, rede privada ligada, sem chave SSH no painel, sem volume, **backup ligado (diário)**, placement group e nome com 2 dígitos.
   - Na DigitalOcean: senha definitiva no painel, Monitoring ligado e Reserved IP associado depois de criar.
5. **Crie o `bancodedados01`.**
   - Mesma região e mesma rede, sem IP alocado, backup obrigatório e, na DigitalOcean, NVMe se couber no orçamento.
6. **Hetzner, primeiro acesso:** `ssh root@<IP>`, digite `yes`, cole a senha temporária do e-mail e **troque a senha**. Faça nas duas máquinas.
7. **Guarde as senhas** no gerenciador (1Password) e cadastre no Termius: uma identidade por servidor, um host com label e tags.
8. **Descubra o seu IP público.**
9. **Crie o firewall no painel** (`<projeto>-fechado`):
   - 80 e 443 para todos.
   - 22 para as VPS e o seu IP.
   - 2377, 2376, 7946 (TCP e UDP) e 4789/UDP só para as VPS.
   - Portas de banco (3306, 5432, 5672, 6379, 27017) para as VPS e, se precisar, o seu IP.
   - 9001 e 9443 só para as VPS.
   - Na Hetzner, remova ICMP e o 22 aberto.
   - Aplique às duas máquinas.
10. **Teste o acesso:** SSH pelo Termius ou pelo terminal a partir do seu IP. Teste o SFTP se for usar.
11. **Hetzner:** se ainda não houver nenhum backup, rode um backup manual uma vez. Na DigitalOcean, espere a primeira janela.
12. **Antes de toda atualização futura:** Shutdown, snapshot, ligar, atualizar, testar e apagar o snapshot.
13. **Para mudar de tamanho:** Shutdown, Rescale/Resize com **CPU e RAM apenas** (dá para voltar) e horário planejado.

## 4. Comandos de referência

| Comando ou ação | Para quê |
| --------------- | -------- |
| `ssh root@<IP_DA_VPS>` | Acessa a VPS como root pela porta 22 (macOS, Windows com OpenSSH, Linux) |
| `yes` (na pergunta do fingerprint) | Aceita o host e grava em `~/.ssh/known_hosts` no primeiro acesso |
| Senha atual + nova senha 2x (no 1º login Hetzner) | Troca a senha temporária do e-mail pela definitiva |
| Painel > Power > **Shutdown** (Hetzner) / **Turn off** (DigitalOcean) | Desliga limpo via ACPI, sem corromper o banco |
| Painel > Backups > Run manual backup (Hetzner) | Backup imediato; ocupa uma das 7 vagas |
| Painel > Snapshots > Take snapshot | Ponto de restauração antes de atualizar |
| Painel > Rescale / Resize ("CPU and RAM only") | Upgrade reversível |
| Painel > Rebuild | Formata (imagem limpa ou snapshot) e mantém o IP |
| Painel > Rescue (Hetzner) / Recovery (DigitalOcean) | Modo de recuperação e reset da senha do root |
| Windows: Recursos opcionais > Cliente OpenSSH | Habilita o comando `ssh` |
| Termius: Keychain > New Identity / New Host / SFTP | Cofre de senhas, hosts com tags e transferência de arquivos |

## 5. Ideias-chave

- **Backup não se discute.** Entra no custo e é repassado ao cliente. Use diário, nunca semanal, e com prioridade máxima na máquina do banco.
- **Antes de atualizar qualquer coisa, tire um snapshot.** Depois que der certo, apague para não pagar à toa.
- **Desligue sempre pelo Shutdown/Turn off.** Power off, Reset e Power cycle corrompem banco de dados.
- **Separe o banco da aplicação desde o primeiro cliente.** São duas máquinas, mesma região, rede privada.
- **Aloque o IP do manager e reaproveite.** IP tem histórico, e o seu fica limpo e sob seu controle.
- **Firewall no provedor, tudo fechado por padrão.** Só 80 e 443 ficam abertas ao mundo. A 22 e os bancos ficam só para as VPS e o seu IP.
- **No upgrade, mexa só em CPU e RAM** para poder voltar. Aumentar o disco não tem volta. Faça desligado e em horário planejado.
- **Use nomes com papel e dois dígitos** (`manager01`, `bancodedados01`), guarde as senhas num gerenciador e gerencie os acessos no Termius.

## 6. Duvidoso ou datado

- **Preços (gravação em 2024, porque ele diz "estamos em 2024"):**
  - Hetzner: 4,50 € (1 vCPU e 2 GB), 6 € (2 vCPU e 4 GB), 7,05 € (3 vCPU e 4 GB), 11–14 € (dedicada de 2 vCPU e 8 GB), cerca de 54 € (16 vCPU e 32 GB), snapshot a 0,011 €/GB.
  - DigitalOcean: 12 US$ (2 GB) e 16 US$ (NVMe), snapshot a 0,06 US$/GB, backup a 30%.
  - Termius: R$ 15 a R$ 50/mês.
  - A Hetzner reajustou preços depois disso: confira antes de orçar.
- **Regiões:** "Hetzner e DigitalOcean não têm São Paulo" vale para a época. Confira se surgiu região na América do Sul.
- **Telas:** os nomes de menus mudam (Primary IPs, Placement Groups, Reserved IP, Rescale, Destroy, Recovery console). Os passos valem pela lógica, não pelo clique exato.
- **Ponto fraco da segurança:** acesso como **root com senha**, sem chave SSH, sem desabilitar login por senha e sem fail2ban. Ele adia para o "nível 2". Para produção real, isso é fraco.
- **Afirmações sem fonte a conferir:**
  - "A Contabo não tem firewall."
  - "Só a Hetzner tem Placement Group."
  - "O console web da DigitalOcean não conecta com firewall ativo."
  - "ARM64 ainda sem suporte nas aplicações."
  - A recomendação de evitar IPv6 é preferência dele, não regra técnica.
- **Ambiguidades da transcrição:**
  - Porta "7943" (provável 7946) e protocolo do 4789 (UDP no padrão Swarm).
  - O passo do Windows 10/11 "Pro".
  - A marcação de "Servidor OpenSSH" é desnecessária só para conectar.
- **Link do "curso completo de Hetzner" no YouTube (#F002):** citado, mas não aparece na transcrição.
- **Ordem das aulas:** a #F036 diz "antes de mostrar o Termius", então pode ter sido gravada antes da #F031.
