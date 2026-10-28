---
tipo: nota-de-curso
curso: Formação Promova Web (Luiz Eduardo)
faixa: "#F040 a #F082"
atualizado: 2026-10-28
---
# Notas 12: Docker Swarm, Traefik, WordPress e instalação do Mautic (aulas #F040 a #F082)
Volta para o [[cursos/formacao-promova-web/CURSO|curso]].

## 1. Resumo da faixa

Início do módulo "02. Setup das Aplicações". São quatro blocos:

1. **Estrutura do stack do Swarm (#F040 a #F055):** anatomia de um arquivo de stack YAML, campo a campo (services, image, hostname, entrypoint/command, volumes, environment, networks, ports, deploy, labels do Traefik). É a base para ler e montar qualquer stack, inclusive de apps que o curso não cobre.
2. **Sistemas base (#F056 a #F065):** deploy pelo Portainer de Postgres, MySQL (Percona), MongoDB, Redis, MinIO e RabbitMQ. Depois, acesso externo aos bancos (Compass, Workbench, pgAdmin) e o conserto do Redis corrompido.
3. **WordPress (#F066 a #F073):** quando vale ou não hospedar por conta própria, a imagem otimizada dele (Dockerpress Apache), o stack, o DNS, o deploy, Redis Object Cache, Action Scheduler e WP-CLI.
4. **Mautic 4 (#F074 a #F082):** limites por número de contatos e conta de memória, stack, DNS, deploy, verificação, atualização pela linha de comando (nunca pelo botão) e integração com SendGrid (API e webhook de bounces).

A arquitetura de referência do curso é um Swarm com duas máquinas. O **manager** (`manager01`) roda Traefik, Portainer e as aplicações. O **worker** (`banco-de-dados-01`) roda os bancos. Todos ficam numa única rede overlay, `network_swarm_public`. O DNS de toda aplicação web aponta para o manager, onde está o Traefik.

> A faixa **não** traz as aulas de instalação do Swarm, do Portainer nem do Traefik. Elas vieram antes, no módulo 01. Aqui o Traefik aparece pelos labels que cada stack usa (#F054, #F060, #F068, #F076), e o Portainer como ferramenta de deploy e operação (Stacks, Services, Containers, Logs, Stats, Console). O checklist da seção 3 junta o que estas aulas pressupõem.

---

## 2. Aula a aula

### Bloco A: anatomia do stack do Swarm

#### #F040 — Estrutura do Stack do Swarm: Visão Geral
- **O que ensina:** todo stack tem a mesma estrutura. Quem entende os componentes consegue ler e adaptar qualquer stack, inclusive de apps que não estão na Promova.
- **Pegadinhas:** dúvidas vão para o Discord, com print e exemplo.

#### #F041 — Sobre o Stack de Exemplo
- **O que ensina:** a aula traz para download um stack modelo todo comentado, com o serviço `whoami`. Os stacks prontos de n8n, Chatwoot, Typebot, Evolution e Postgres seguem a mesma estrutura.
- **Passo a passo:** baixar o modelo e editar no **VS Code**.
- **Uso:** é a base para montar o stack de um app que só tem imagem Docker e não tem stack pronto.

#### #F042 — Visão Geral de um Stack do Docker
- **O que ensina:** o stack é um arquivo **YAML** (texto indentado). A hierarquia vem da indentação.
- **Estrutura mínima:** quatro chaves no mesmo nível: `version`, `services`, `volumes` (opcional) e `networks` (sempre presente).
- **Pegadinhas:**
  - Um caractere fora do alinhamento e o stack "simplesmente não funciona".
  - O VS Code mostra as guias de indentação e acusa o erro.
  - O stack guarda toda a configuração da aplicação. Guarde, faça backup e versione.
  - Conselho de estudo: primeiro assista com atenção, depois aplique. Instale, apague e reinstale para ganhar "milhagem".

#### #F043 — A Importância do Stack do Docker
- **Decisão:** o stack guarda segredos que não podem se perder: senha do banco, endereço do Redis e principalmente a **Encryption Key** (no n8n, por exemplo). Ela não pode ser trocada depois que a aplicação é criada.
- **Regra de ouro:** o original do stack fica **no seu computador**, num lugar confiável com backup. Ele aparece em três lugares:
  - Original: no seu computador, editado no VS Code.
  - Cópia: no Portainer, colada a partir do original.
  - Backup e versões: uma pasta por cliente, sincronizada (Drive, OneDrive, Dropbox ou iCloud), mais HD externo. Toda mudança gera uma nova versão, por exemplo um zip com a data.
- **Pegadinhas:**
  - Não edite direto no Portainer. Ele também pode ter bug, e se não abrir você perde o stack.
  - Não edite direto no servidor. Restaurar um backup demora, e ter o arquivo local já salva a Encryption Key.
  - Quem chegou agora ao open source "não tem a malícia" de gestão de servidor. Vazar ou perder o stack põe o cliente e a sua empresa em risco.

#### #F044 — Definição de Serviços no Stack
- **Decisão de arquitetura:** **um serviço por stack**.
  - Se vários serviços ficam num stack só, um deploy atualiza todos. Exemplo do n8n: você quer escalar só os webhooks sem mexer em worker e editor.
  - Única exceção do curso: o **Portainer**, cujo serviço principal e agent pareiam uma chave e reiniciam juntos.
- **Compose x Swarm:** o Compose define tudo junto e trabalha com dependência (espera um serviço subir para subir outro). Por isso não serve para produção. No Swarm, cada serviço é independente.
- **Nome do serviço:**
  - Tem que ser **único no Swarm inteiro**.
  - Só letras minúsculas, números e underline. Nada de espaço, maiúscula, acento ou caractere especial.
  - Use o nome do app ou do papel dele: `n8n_admin`, `n8n_worker`, `n8n_webhook`.
  - Vários do mesmo app num servidor: use o domínio sem pontos, como `<sub>_<dominio>_com_admin`.

#### #F045 — Definição da Imagem do Container
- **O que é a imagem:** bibliotecas, ambiente e código já compilados ("o CD"). Formato: `organizacao/imagem:tag`, por exemplo `traefik/whoami:v1.10`. Imagens oficiais do Docker não têm a organização (`postgres:16-alpine`, `percona:8`). O registro padrão é o Docker Hub, na aba **Tags**.
- **Regra:** **não use `latest`**. Fixe a versão.
  - O `latest` muda sozinho: um simples redeploy ou reinício do servidor já baixa a versão nova e atualiza o app sem você querer.
  - A versão mais nova não é a mais testada.
- **Homologação:** teste a versão nova no laboratório e só depois atualize. Ficar duas ou três versões atrás e então testar é normal. "Seja menos emocionado com recurso novo"; preze a estabilidade.
- **Ritmo de releases citado:**
  - n8n: quase semanal.
  - Typebot: todo começo de mês.
  - Chatwoot: a cada um ou dois meses.
  - Evolution: mensal.
- **Passo a passo:** no Docker Hub, abra Tags, clique na versão e copie o texto de `pull` que aparece no topo (contém o nome completo da imagem).
- **Datado:** no primeiro curso de Docker ele usava `latest`. Mudou de ideia por causa do ritmo de updates.

#### #F046 — Definição do Hostname do Container
- **O que ensina:**
  - Na rede Docker, os containers se acham pelo **nome do serviço**, sem IP.
  - O `hostname` é o nome interno da máquina. Ajuda a depurar, e algumas aplicações fazem cache dele.
- **Passo a passo:** usar sempre a linha dinâmica que gera `servico.1`, `servico.2`, e não removê-la. Fica pronta para quando o nível 2 escalar réplicas.
  ```yaml
  hostname: "{{.Service.Name}}.{{.Task.Slot}}"   # reconstrução; ele cita "Service.name … whoami.1"
  ```

#### #F047 — Definição do Entrypoint do Container
- **O que ensina:**
  - `entrypoint` é o executável.
  - `command` são os parâmetros passados para ele.
  - Os dois são opcionais quando a imagem já traz um padrão. Você usa quando quer mudar parâmetros.
- **Exemplos:** o n8n usa só `command`. Os bancos usam `command` para passar parâmetros de configuração.

#### #F048 — Definição dos Volumes do Container
- **Conceito:** no Docker tudo é **efêmero**. Todo update apaga o container e cria outro do zero. Volume é a pasta que sobrevive a isso. Hoje quase só banco de dados e apps PHP (WordPress, Mautic) precisam de volume.
- **Sintaxe:**
  ```yaml
  services:
    app:
      volumes:
        - container_data:/var/www/html
  volumes:
    container_data:
      external: true
      name: container_data
  ```
- **Por que `external: true`:** usa o volume existente ou cria se precisar, e permite compartilhar o volume entre serviços (necessário ao escalar WordPress, Mautic e Chatwoot). No curso, todo volume é externo.
- **Pegadinha:** o nome do volume declarado no serviço tem que ser igual ao do bloco `volumes:` no fim do arquivo.

#### #F049 — Definição das Variáveis de Ambiente do Container
- **O que ensina:**
  - O Docker existe desde 2013. As apps modernas se configuram por **variáveis de ambiente**, que são a parte mais importante do stack (por isso, de novo: backup e versão).
  - O `environment` é uma lista (`- CHAVE=valor`).
  - Uma variável que o sistema não conhece é ignorada, sem erro.
  - O que muda de um sistema para outro é basicamente o bloco de variáveis (e às vezes o entrypoint). O resto do stack é igual.

#### #F050 — Definição da Rede do Container
- **O que ensina:**
  - Existe a rede da VPS (externa) e a **rede overlay virtual do Docker**. Ela é criptografada e se estende por todas as máquinas do Swarm: cada nó novo aumenta a mesma rede.
  - Quem invade a VPS não acessa a rede Docker.
  - Containers em redes diferentes não se falam.
- **Decisão:** **uma rede só** para tudo. Mais de uma só aumenta a complexidade.
- **Sintaxe:**
  ```yaml
  networks:
    network_swarm_public:
      external: true
      name: network_swarm_public
  ```
- **Datado:** até a versão 3 do curso a rede se chamava `network_public`. Agora é `network_swarm_public`, compatível com o instalador. Confira o nome da sua rede no Portainer, em Networks, na rede overlay que não é a `ingress`.

#### #F051 — Definição das Portas Publicadas do Container
- **Conceito:**
  - Fora do Docker, instalar o MySQL já expõe a porta 3306 ao mundo.
  - No Docker, a porta só existe dentro da rede overlay até você declarar `ports:`. Depois disso fica acessível de fora.
- **Regra:** **toda porta exposta é uma brecha de segurança**. Na dúvida, deixe o bloco `ports` comentado com `#`.
  ```yaml
  # ports:
  #   - 8080:8080     # externa:interna — só publique com firewall liberando IPs específicos
  ```
- **Pegadinhas:**
  - Muito tutorial do YouTube erra aqui. Desconfie de código pronto da internet ("ovo da serpente").
  - Publicou a porta, criou regra de firewall.
  - Tráfego interno da rede Docker não precisa de firewall.
  - Provedor sem firewall: troque de provedor. Ele cita a Contabo (transcrição: "contábil") como exemplo a evitar.

#### #F052 — Definições de Deploy, Parte 1
- **Hierarquia:** **stack → serviço → container**. Do bloco `deploy` para cima é configuração do container. O `deploy` é configuração do serviço: onde roda, quantas réplicas, quantos recursos.
- **Decisão:** para ele, é a maior vantagem do Docker. No nível 1 usa só o básico. Escalabilidade fica para o nível 2 ("feijão com arroz bem feito primeiro").

#### #F053 — Definições de Deploy, Parte 2
- **Modos:**
  - `mode: replicated` com `replicas: N`.
  - `mode: global`: uma instância por nó do Swarm.
  - A Evolution só roda com 1 réplica. Bancos, WordPress, Mautic, MinIO e Rabbit também ficam em 1.
- **Placement:**
  - Apps vão para `node.role == manager`.
  - Bancos vão para `node.hostname == banco-de-dados-01`.
  - Por isso a VPS precisa nascer com um nome que preste.
- **Resources (limites):** sem limite, um container pode usar 100% da máquina e travá-la ou corromper o banco. O limite total deve ficar em **no máximo cerca de 80% da máquina**.
  ```yaml
  deploy:
    mode: replicated
    replicas: 1
    placement:
      constraints:
        - node.role == manager
        # - node.hostname == banco-de-dados-01
    resources:
      limits:
        cpus: "1"        # aceita fração: 0.5, 1.5, 1.9
        memory: 1024M    # inteiro, em MB
  ```

#### #F054 — Definição dos Labels de Serviço (Traefik)
- **Decisão de arquitetura:** o Traefik é o proxy reverso. A configuração dele é **descentralizada**: vive nos `labels` de cada serviço, não num arquivo central como no Nginx.
  - Subir o serviço cria a rota sozinho; remover o serviço remove a rota.
  - Você nunca reinicia nem edita o Traefik.
  - O Nginx não é ruim, só que o Traefik é nativo dessa lógica.
- **O que os labels dizem:**
  - habilita o Traefik no serviço;
  - regra de host (o domínio);
  - porta interna;
  - redirecionamento de HTTP para HTTPS;
  - Let's Encrypt como gerador do certificado.
- **O que você troca:** em geral só o domínio. O resto é padrão em toda aplicação.
- **Forma típica (reconstrução):** os nomes exatos dos labels não são lidos na aula. Confira no stack baixado.
  ```yaml
  deploy:
    labels:
      - traefik.enable=true
      - traefik.http.routers.<servico>.rule=Host(`<SEU_DOMINIO>`)
      - traefik.http.routers.<servico>.entrypoints=websecure
      - traefik.http.routers.<servico>.tls.certresolver=letsencryptresolver
      - traefik.http.services.<servico>.loadbalancer.server.port=<PORTA_INTERNA>
      - traefik.http.services.<servico>.loadbalancer.passHostHeader=true
      # + middleware/entrypoint de redirect http→https
  ```

#### #F055 — Considerações Finais
- Refazer o módulo, montar um servidor de teste, instalar, apagar e reinstalar. Entender, não copiar e colar.

### Bloco B: sistemas base no Swarm (Portainer)

**Ritual de deploy que se repete em toda aula:**
1. Editar o stack no PC e copiar.
2. No Portainer: **Stacks → Add stack**, colar.
3. Dar ao stack o **mesmo nome do serviço**.
4. Desmarcar o *Access control* (há um usuário só).
5. **Deploy the stack**.
6. Em **Services**, acompanhar o status *Preparing* (baixando a imagem no nó de destino) até *Running*.
7. Em **Containers → Logs**, confirmar a mensagem de "pronto". Logs podem ir para o suporte: Lines = 1000 ou mais, depois *Download logs*. Os logs não trazem senha.
8. Em **Stats**, ver memória e CPU. 1 CPU = 100%, 2 CPUs = 200%.
9. Em **Console**, abrir um shell (bash se houver, sh sempre existe).

**Ritual de update (recurso ou versão):**
1. Alterar o arquivo local.
2. Em Stacks, abrir o stack, ir em **Editor**, apagar o conteúdo e colar o novo.
3. Marcar **Prune services**.
4. **Re-pull image** marcado só se quiser baixar imagem nova.
5. **Update**.
6. Conferir os logs e apagar os containers antigos (os "vermelhinhos").

O mais comum é subir CPU ou memória ao ver o Stats perto do limite. Trocar a versão de banco é raro.

#### #F056 — Configuração dos Sistemas Base: Instalação do Postgres
- **Decisões:**
  - O Postgres é o banco mais popular hoje. A era Node trocou o kit PHP + MySQL por Node + Postgres. Só WordPress e Mautic usam MySQL no curso.
  - Banco de dados você instala e esquece: não atualiza, não reinicia, faz backup diário.
- **Imagem:** oficial, `postgres:16-alpine`.
  - Alpine é menor.
  - A tag `16-alpine` aceita qualquer 16.x (updates *minor* são seguros) e nunca vai para 15 ou 17 (*major* é o que quebra).
  - Quem quiser travar mais pode usar `16.3-alpine`.
- **Stack:**
  - Serviço `postgres`. É o hostname que n8n, Chatwoot e Typebot vão usar.
  - Rede `network_swarm_public`.
  - `entrypoint: docker-entrypoint.sh`, sem alterar.
  - `command`: `postgres -c max_connections=200`, suficiente para Chatwoot, Typebot, n8n, Metabase etc.
  - Dois parâmetros extras que **desligam a reserva do WAL** (Write-Ahead Log, usado só em réplicas). Servem para corromper menos quando o aluno reinicia o servidor. Os nomes exatos não são lidos (transcrição incerta).
  - `ports: 5432:5432` publicada, porque o firewall só libera os nós do Swarm e o PC dele. Também será usada para backup no nível 2.
  - Volume `postgres_data:/var/lib/postgresql/data`.
  - `POSTGRES_PASSWORD=<SENHA>`: longa e **sem caractere especial**, que atrapalha no stack.
  - Variável que **habilita autenticação por senha**, desligada por padrão no Postgres 16 (o 15 não tinha isso). O nome exato não é dito (transcrição incerta).
  - Deploy em `node.hostname == banco-de-dados-01`, com 1 CPU e 1024M.
- **Datado:** o PgBouncer, que ficava na frente na versão anterior do curso, saiu do nível 1 e passou para o nível 2.
- **Dica:** no Console, conecte como usuário `postgres` (não root) para usar o `psql` direto.
- **Observação:** em repouso, o Postgres usou cerca de 70 MB e o MySQL cerca de 500 MB.

#### #F057 — Instalação do MySQL (Percona 8)
- **Decisão:** usar o **Percona**, fork do MySQL depois que Sun e Oracle fecharam o código.
  - Motor XtraDB, mais otimizado.
  - Para o Mautic é obrigatório: "não se usa MySQL normal nem MariaDB com Mautic", porque ele escreve 24 h por dia e faz consultas pesadas.
  - Imagem oficial `percona:8` (aceita toda a série 8, nunca a 9). O MySQL 5.7 está aposentado.
- **Stack:**
  - Serviço `mysql`: hostname de WordPress e Mautic.
  - `command` com parâmetros:
    - charset `utf8mb4` e collation padrão do servidor (acentos e emoji), para não depender do dev lembrar;
    - **`sql_mode` vazio**, exigência do Mautic;
    - autenticação padrão por senha (`mysql_native_password`);
    - `max_allowed_packet` de 512 MB (o Mautic trafega segmentos grandes);
    - porta 3306.
  - `ports: 3306:3306` só com firewall. Senão, comente.
  - Volume `mysql_data:/var/lib/mysql`.
  - `MYSQL_ROOT_PASSWORD=<SENHA>`: longa, sem especiais, **uma por servidor**, sem repetir senha.
  - `TZ=America/Fortaleza`: fuso -3 sem horário de verão, importante para relatório no Metabase.
  - Placement `banco-de-dados-01`, com 1 CPU e 1024M. A máquina de bancos dele tem 3 CPUs e 4 GB.
- **Pegadinhas:**
  - O `sql_mode` limpo pode quebrar outras aplicações. Se precisar de MySQL para outra coisa, suba um **segundo MySQL** com outro nome de serviço e **outro volume**.
  - Para trocar a porta, mude no `command` e no `ports`.
  - Em Stats, memória perto do limite ou CPU perto de 100% é hora de subir o recurso.

#### #F058 — Instalação do MongoDB
- **Quando usar:** opcional. Recomendado com a Evolution API e com o n8n. É o banco NoSQL mais amigável para quem vem do no-code e também serve de cache.
- **Imagem:** `mongo:7`. O 8 estava em beta: espere testar e não use `latest`.
- **Stack:**
  - Serviço `mongodb`.
  - `command: mongod --port 27017`.
  - Porta publicada, com firewall.
  - **Dois volumes**: dados em `/data/db` e autenticação em `/data/configdb`.
  - Quatro variáveis:
    - usuário root à sua escolha (`MONGO_INITDB_ROOT_USERNAME`);
    - senha (`..._PASSWORD`);
    - **`PUID=1000` e `PGID=1000`**, que fixam o dono dos arquivos entre recriações.
  - Placement `banco-de-dados-01`, com 1 CPU e 1 GB.
- **Pegadinha:** os logs do Mongo são muito verbosos. Problema típico é disco cheio.

#### #F059 — Instalação do Redis
- **Conceito:** sistema de cache e fila (fila do n8n, Chatwoot, cache do WordPress). Roda na RAM, é **extremamente sensível** e o "calcanhar de Aquiles" da stack.
- **Decisão nova no curso:** **um Redis por aplicação** (`redis_n8n`, `redis_chatwoot` etc.). Postgres e MySQL podem ser compartilhados; o Redis não, porque cada app o usa de um jeito agressivo. Ele chegou a isso depois de mais de 5 mil instalações.
- **Imagem:** `redis:7.2-alpine` (cerca de 15 MB, contra 48 MB da Debian). Não use só `7`, porque updates já quebraram gente.
- **Stack:**
  - `command: redis-server --appendonly yes --port 6379`.
  - Opção comentada com `--requirepass <SENHA>`, só se for expor a porta.
  - Sem `ports`: nunca expor sem necessidade.
  - Volume `redis_data:/data`. O **append only** persiste em disco a fila do n8n e do Chatwoot, que sem ele some num reinício.
  - Placement no nó de banco, com 1 CPU e **2 GB**. Faltar memória ao gravar corrompe o banco.

#### #F060 — Instalação do MinIO
- **O que é:** object storage compatível com AWS S3. Opcional para Chatwoot, Typebot e n8n.
- **Imagem:** `minio/minio:RELEASE.<data>` (ex.: release de 2024-05-27). O versionamento é por data, não semver. Aqui o `latest` "não seria crime", mas a regra continua: fixe a versão.
- **Stack** (um serviço só, `minio`):
  - `command: server /data --console-address ":9001"`, sem mudar.
  - Volume `minio_data:/data`.
  - Variáveis:
    - `MINIO_ROOT_USER` e `MINIO_ROOT_PASSWORD`. Valem só na primeira subida: mudar depois no stack não muda nada.
    - URL do **console** (painel admin, "endereço secreto"). Ex.: `minioconsole.<SEU_DOMINIO>`.
    - URL do **servidor S3** (pública, a que as apps usam). Ex.: `s3.<SEU_DOMINIO>`.
  - Deploy no **manager** (no nó de banco não), com 1 CPU e 1 GB. É leve em CPU e RAM e pesado em disco: se for grande, use VPS própria.
  - **Dois roteadores no Traefik**: um para o S3 (porta 9000) e outro para o console (porta 9001), cada um com redirect HTTPS e Let's Encrypt.
- **DNS (Cloudflare):**
  - Dois **CNAME** apontando para `manager01.<SEU_DOMINIO>`.
  - **Proxy desligado** (nuvem cinza).
  - **Comentário** em cada registro, para documentar.
- **Regra crítica (Let's Encrypt):** **primeiro o DNS propagado, depois o deploy**.
  - Se o Let's Encrypt não acha o DNS, pune com 15 minutos de espera a cada tentativa.
  - O Cloudflare propaga em segundos. Outros provedores, de uma hora a um dia.
  - Verificação: **MXToolbox → CNAME Lookup**, até aparecer "DNS Record Published / Found".
- **Teste:** o console abre a tela de login. O endereço S3 deve fazer um redirect.

#### #F061 — Instalação do RabbitMQ
- **Quando usar:** opcional, mas muito recomendado.
  - Na Evolution: webhooks e mensagens vão para a fila.
  - No n8n: fila profissional.
- **Imagem:** `rabbitmq:3.12.14-management-alpine`.
  - `management` traz o painel web; sem ele, só a API.
  - Alpine tem 75 MB, contra 107 MB.
  - O 4 estava em beta.
  - Updates dentro da 3.12 são tranquilos. Para a 3.13, olhe a comunidade antes. Não dá para fazer downgrade.
- **Stack:**
  - **`hostname: rabbitmq` fixo.** O Rabbit grava o banco pelo hostname. Sem fixar, cada container novo muda o hostname e o banco "some". Nunca troque.
  - `entrypoint: docker-entrypoint.sh`, `command: rabbitmq-server`.
  - Variáveis:
    - **Erlang cookie** (`RABBITMQ_ERLANG_COOKIE`): fixo para sempre, sem especiais nem espaço. Trocar perde o acesso.
    - **vhost padrão `default`** no lugar de `/`, que é incompatível com alguns sistemas.
    - Usuário e senha: os mesmos do painel e das integrações.
  - Porta AMQP **5672** comentada. Publique só se outra máquina fora do Swarm consumir a fila, e com firewall.
  - Volume em `/var/lib/rabbitmq`.
  - Deploy no **manager**. Fila é dado temporário e não deve dividir recurso com os bancos. Se for grande, use VPS própria.
  - 1 CPU e 1 GB.
  - Label do Traefik com **porta 15672** (painel).
- **DNS:** CNAME `rmq.<SEU_DOMINIO>`, proxy off.
  - **Regra:** não use o nome do software na URL (nada de `rabbitmq.`). Use sigla ou outro nome.

#### #F062 — Acesso Externo ao MongoDB
- **Três condições:** porta publicada, firewall do provedor liberando 27017 para os IPs certos (exemplo dele: Hetzner) e um CNAME bonito para os bancos (`db.manager01.<SEU_DOMINIO>`) no lugar do IP.
- **Ferramenta:** **MongoDB Compass**, oficial e gratuito. Conexão: host:porta, Authentication = Username/Password com o usuário do stack.
- **Dica:** o painel de performance mostra operações/s, leituras e escritas, rede, memória e coleções mais usadas.

#### #F063 — Acesso Externo ao MySQL
- **Usos:** Looker Studio, Appsmith, manutenção pelo PC.
- **Passo a passo:**
  1. Porta 3306 publicada.
  2. No firewall, liberar o IP das duas máquinas e o IP público do seu PC (veja em meuip.com.br).
  3. No **MySQL Workbench**: host `db.<...>`, porta 3306, usuário `root`, senha em *Store in Keychain*, depois *Test Connection*.
- **Pegadinhas:**
  - Não chame o CNAME de `mysql.`: fica visado.
  - Passar IP para cliente é amador, e o IP pode mudar.
  - Acesso remoto é mais lento por latência.

#### #F064 — (sem título) Acesso externo ao Postgres
- **Decisão:** usar **pgAdmin desktop**, não a versão web. O mesmo vale para o phpMyAdmin.
  - Painel web exposto só tem login e senha, e bots ficam tentando 24 h.
  - Banco com senha mais firewall restrito é mais seguro.
- **Passo a passo:**
  1. Porta 5432 publicada e no firewall.
  2. No pgAdmin: *Add New Server*, host `db.<...>`, porta 5432, maintenance DB `postgres`, usuário `postgres`, salvar a senha.
- **Observação:** o pgAdmin desktop tem quase 1 GB no Mac.

#### #F065 — (sem título) Redis corrompido: como resetar
- **Causas:** disco cheio, desligamento abrupto da VPS (botão de power no painel do provedor) ou falha da VPS.
- **Passo a passo no Portainer:**
  1. Services → redis → **Mounts**: remover o volume e *Apply changes* (o Redis sobe sem volume).
  2. Remover o serviço ou container.
  3. Em **Volumes**, apagar o `redis_data` corrompido.
  4. Em Stacks, dar **redeploy** no stack do Redis. Ele recria o volume vazio.
  5. Subir de novo n8n e Chatwoot.
- **Aviso:** perde-se o conteúdo do Redis, como as filas pendentes. É um reset.

### Bloco C: WordPress

#### #F066 — WordPress: Visão Geral
- **Ressalva:** é o **único** sistema em que ele questiona hospedar por conta própria.
  - É a cara da empresa: o cliente reclama no site quando o resto cai. Se ele fica junto da infra, cai junto e atrapalha SEO e campanhas.
  - Precisa de **ajuste fino de software**, não só CPU e RAM.
  - Latência pesa no PageSpeed e no GTmetrix, e muitas VPS ficam na Alemanha ou nos EUA.
  - E-commerce e excesso de plugins pesam.
- **Alternativas gerenciadas que ele usa ou cita:** SiteGround, WP Engine, Hostinger e Napoleon (estas duas no Brasil).
- **Conclusão:** para a maioria dos clientes o self-hosted serve. Para cliente muito criterioso com performance, avalie a hospedagem gerenciada.

#### #F067 — Sobre a Imagem do WordPress
- **Decisão:** a imagem oficial `wordpress` (mais de 1 bilhão de downloads) é só **base**: Apache e PHP sem otimização e sem bibliotecas de imagem.
- O curso usa a imagem dele, **Dockerpress Apache** (GitHub do autor). É o WordPress original com:
  - ajustes de cache e memória;
  - bibliotecas de imagem para thumbnails;
  - plugins e cron já configurados.
- É a única aula do curso fora da imagem oficial. Usar a oficial também funciona.

#### #F068 — Visão Geral do Stack do WordPress
- **Pontos-chave:**
  - **Não escala por réplica**: uma instância.
  - `entrypoint` padrão e `command` que roda o **Apache**. Ele diz que um Apache bem ajustado é rápido; a fama ruim vem da hospedagem compartilhada. OpenLiteSpeed fica para o curso avançado.
  - **A aplicação mora no volume** `/var/www/html`. **Atualiza-se o WordPress pelo painel do próprio WordPress**, não trocando a imagem.
  - A maior parte da configuração fica no `wp-config.php` ou em plugins. Há poucas variáveis de ambiente.
- **Variáveis** (os nomes seguem a imagem dele; confira no stack baixado):
  - Banco:
    - nome do banco;
    - host `mysql` (o nome do serviço);
    - porta 3306;
    - usuário `root`;
    - senha do MySQL;
    - só MySQL. SQLite existe, mas é para sistema embarcado: não use.
  - Redis:
    - host `redis` (o nome do serviço);
    - **índice de banco Redis separado por sistema** (WordPress no 1, n8n no 2, Typebot no 3…).
  - `VIRTUAL_HOST=<SEU_DOMINIO>`: para trocar o domínio, mude aqui e redeploy. A imagem reescreve as URLs.
  - Admin inicial:
    - usuário, senha e **e-mail válido** (recuperação de senha);
    - **vale só na primeira subida**: trocar a senha depois, só pelo painel.
  - Idioma `pt_BR`.
- **Deploy:** manager ou qualquer worker.
- **Traefik:** roteador com o mesmo nome do serviço, `Host(<SEU_DOMINIO>)`, porta 80.
- **Pegadinha:** se renomear o serviço, troque todos os nomes nos labels.

#### #F069 — Configurando o DNS do WordPress
- **Passo a passo:**
  - Domínio raiz: registro A (ou CNAME) com nome `@` apontando para o manager.
  - Subdomínio, como landing page: nome `lp`.
  - Proxy off e comentário no registro.
- **Por que o manager:** é onde roda o Traefik, que faz proxy reverso e load balancer e encaminha para onde o serviço estiver no Swarm. Daria para ter uma máquina só para o Traefik.
- **Tempos de propagação citados:**
  - Cloudflare: segundos (mas na gravação levou cerca de meia hora).
  - Registro.br: cerca de 1 h.
  - GoDaddy: 2 a 3 h nos dias ruins.
  - Locaweb: o dia inteiro.
  - Pode chegar a 48 h.

#### #F070 — Deploy do WordPress no Swarm
- **Pré-requisitos:** DNS propagado (conferido no MXToolbox) e **MySQL e Redis em Running**.
- **Punição do Let's Encrypt:** 15 minutos por tentativa falha. Na #F077 ele completa: depois de 4 tentativas, 24 h.
- **Facilidade da imagem:** cria o banco se ele não existir. A maioria dos sistemas (Chatwoot, n8n…) **exige criar o banco antes**.
- **Passo a passo:**
  1. Colar o stack, dar o nome `wordpress` e fazer o deploy.
  2. A imagem tem cerca de 1 GB, então o *Preparing* demora.
  3. Nos logs aparecem: download do WP, `wp-config`, plugins e, no fim, a mensagem "Dockerpress", que indica pronto.

#### #F071 — Sobre o Redis Cache e o Action Scheduler
- **Teste:** abrir o domínio (aparece o tema padrão com SSL) e fazer login em `/wp-admin` com o admin do stack.
- **Action Scheduler** (da Automattic/WooCommerce):
  - Substitui o WP-Cron, que roda tarefas de fundo **durante as visitas** e atrasa as páginas.
  - A imagem agenda um cron do Linux **a cada minuto**. A página só serve a página, e e-mails, cache, estoque e posts agendados rodam em segundo plano.
  - Também alivia o painel logado (heartbeat).
- **Redis Object Cache:**
  - O PHP é stateless: cada requisição sobe e morre, e com 600 acessos martela o banco.
  - O plugin guarda no Redis consultas e páginas geradas. A ordem de grandeza cai de cerca de 1 s para cerca de 20 ms.
  - O botão *Flush cache* esvazia, e o cache se reconstrói com as visitas.

#### #F072 — Sobre o WP-CLI
- **O que é:** CLI oficial do WordPress. Faz tudo o que a interface faz e salva quando o painel não abre.
- **Uso:** Portainer → container do WordPress → Console → Connect.
- **Comandos citados:**

  | Comando | Para quê |
  | ------- | -------- |
  | `wp help` | lista todos os comandos |
  | `wp plugin install <slug> --activate` | baixa e ativa um plugin |
  | `wp plugin activate <slug>` | ativa um plugin |
  | `wp plugin deactivate <slug>` | derruba um plugin que travou o site |
  | `wp plugin auto-updates …` | atualizações automáticas de plugins |
  | `wp plugin delete`, `get`, `is-active`, `is-installed` | outras operações de plugin |

- **Referência:** developer.wordpress.org/cli. O entrypoint da imagem faz todo o setup via WP-CLI.

#### #F073 — Agradecimentos
- Dá para ter quantos WordPress quiser no servidor, mudando o nome do serviço (e o volume). MySQL e Redis já ficam prontos para isso.

### Bloco D: Mautic 4

#### #F074 — Mautic: Visão Geral
- **O que é:** automação de marketing open source com cerca de 10 anos. Compete com ActiveCampaign e Salesforce.
  - Faz segmentação, campanhas, broadcast, rastreamento de links e de contatos.
  - Não é bot nem CRM.
- **Filosofia:** **não escale antes de precisar** ("kart antes da Fórmula 1"). A instalação padrão atende por muito tempo.

#### #F075 — Sobre Limites do Mautic
- **Faixas por número de contatos:**

  | Contatos | Situação | Recomendação |
  | -------- | -------- | ------------ |
  | até 50 mil | Mautic pequeno, pouca manutenção | VPS normal |
  | 50 mil a 100 mil | "luz amarela": funciona, mas fica mais lento; alinhe a expectativa do cliente | Avaliar upgrade de máquina |
  | mais de 100 mil | Fora de VPS | Máquina dedicada ou RDS (na PowerTik ele faz assim); caso a caso, fora do escopo |

- **Metáfora:** o Mautic é um **caminhão**. Forte e lento, um disparo pode levar 2 ou 3 dias.
- **Regra de dimensionamento:**
  - **1 GB de RAM a cada 20 mil contatos**; a CPU acompanha.
  - Mínimo de 2 GB. Ele prefere 4 GB e 2 núcleos ("dual core é o mínimo há 20 anos").
  - Exemplo dele: 100 mil contatos dá cerca de 5 GB só para o Mautic, numa máquina de cerca de 10 GB.
- **Negócio:**
  - 100 mil contatos no ActiveCampaign custam de R$ 1 mil a R$ 2 mil por mês. Uma máquina para Mautic de 50 mil contatos sai por cerca de R$ 400.
  - Não dê o Mautic de brinde no contrato: automação de marketing é o que mais dá dinheiro.
  - Migrar de máquina não perde nada, porque tudo está no banco.

#### #F076 — Visão Geral do Stack do Mautic
- **Decisões:**
  - Um stack e um container com web e cron juntos, para até cerca de 100 mil contatos. Escalar significa dividir em partes (curso posterior).
  - **Mautic 4, não o 5.** O 4 tem 3 anos de estrada. O Mautic é enorme, escrito quase do zero, e o release às vezes é semestral: se pegar um bug, você convive com ele. Ele previa migrar só no 5.1 estável.
- **Imagem:** `mautic/mautic:v4`.
- **Volume** `mautic_data:/var/www/html`:
  - Igual ao WordPress, **a aplicação mora no volume**.
  - Trocar a imagem **não atualiza** o Mautic.
  - Apagar container ou stack não perde o Mautic. Só **não apague o volume**.
- **Command:** Apache. Segundo ele, é o oficialmente recomendado e vem muito ajustado.
- **Variáveis:** valem **só na primeira execução**. Depois tudo vive no `local.php` do volume, e mudar o stack não muda nada.
  - Nome do banco (`mautic`). Se não existir, ele cria.
  - Host `mysql`, porta 3306, usuário `root` e senha. **Só MySQL.**
  - Admin inicial: e-mail, usuário e senha.
  - URL do Mautic, usada nas URLs dos e-mails. Mudar o endereço depois não é por aqui.
  - **Trusted proxies**, obrigatório porque o Traefik está na frente.
- **Deploy:**
  - 1 réplica no manager.
  - Se a previsão é chegar a 50 mil contatos, crie já uma máquina própria.
  - Começo: 1 CPU e 2 GB. Aumente olhando o Stats conforme a base cresce.
- **Traefik:**
  - Roteador com o mesmo nome do serviço, porta 80, Let's Encrypt e redirect HTTPS.
  - *pass host header*.
  - `Host(mkt.<SEU_DOMINIO>)`: o mesmo endereço da variável de URL. O label é o que vale para o roteamento.

#### #F077 — Configurando o DNS do Mautic
- **Passo a passo:** CNAME `mkt` apontando para `manager01.<SEU_DOMINIO>`, proxy off, comentário "Mautic, ferramenta de automação".
- **Por que CNAME:** prático e mais rápido de gerenciar. Registro A com IP também funciona, mas muitos IPs fazem o Cloudflare reclamar.
- **Documente o DNS** para a equipe e para você no futuro: "o que é esse `db`? acesso aos bancos; `painel`? Portainer".
- **Punição do Let's Encrypt:** 15 minutos por tentativa e, **após 4 tentativas, 24 h**. Espere o MXToolbox mostrar "DNS Record Published".

#### #F078 — Deploy do Stack do Mautic no Swarm
- **Pré-requisito:** MySQL rodando. O Mautic não usa Redis.
- **Passo a passo:** colar o stack, dar o nome `mautic`, desmarcar o Access control e fazer o deploy.
- **Logs esperados, em ordem:**
  1. "Mautic not found"
  2. download e cópia
  3. criação do banco
  4. host, banco e usuário
  5. instalação com o admin do stack
  6. migrations
  7. "instalação completa", cron ativado, iniciando o Mautic
- **Dica:** leia o log **antes** de abrir a URL, enquanto está limpo.
  - Deu certo: aparece a tela de login.
  - Deu erro: aparece o "Mautibot" com mensagem de erro.
  - Desligue o *auto-refresh* do log para conseguir ler.

#### #F079 — Verificando a Instalação do Mautic
- **Passo a passo:** primeiro login com o admin do stack, que leva ao dashboard. A versão aparece no rodapé (na gravação, 4.4.9). O sininho avisava da 4.4.12.
- **Pegadinha:** **nunca atualize pelo sininho** no Mautic 4.
- **Engrenagem → System Info**, com quatro áreas:
  - PHP e configurações;
  - recomendações (a imagem Docker não tem nenhuma);
  - **permissões de pastas e arquivos**;
  - banco (MySQL 8.0.36, Percona);
  - **Log**.
- **Rotina:** uma vez por semana, olhar o log e as permissões. Nem todo log é erro: pode ser um lead apagado no meio de uma campanha ou uma conexão perdida e recuperada.

#### #F080 — Atualização do Mautic
- **Por que não usar o botão da interface:**
  - Update tem duas etapas: trocar arquivos (segundos) e rodar as **migrations** do banco (índices, campos).
  - O botão roda dentro do servidor web, com **timeout de cerca de 1 minuto**.
  - Com base grande, as migrations passam disso, o Apache mata o processo e o Mautic fica "meio pé numa versão, meio na outra".
- **Passo a passo:**
  1. **Backup** da máquina ou do banco antes. Se der errado, não tem conserto: volta o backup.
  2. Portainer → container do Mautic → Console. Você cai em `/var/www/html`.
  3. `ls -la` mostra que o dono dos arquivos é `www-data`. **Nunca rode como root**: quebra cache e permissões.
  4. Rodar os comandos como `www-data` (os atalhos `m:u:f` e `m:u:a` são aceitos):
     ```bash
     sudo -u www-data php bin/console mautic:update:find           # m:u:f — só verifica
     sudo -u www-data php bin/console mautic:update:apply          # m:u:a — baixa e troca arquivos (confirma "yes")
     sudo -u www-data php bin/console mautic:update:apply --finish # aplica as migrations (pode levar minutos/horas)
     ```
  5. Recarregar o dashboard e conferir a versão no rodapé.
- **Datado:** no Mautic 5 o botão sai e o update passa a ser pela imagem.

#### #F081 — Configurando o SMTP com SendGrid
- **Passo a passo:**
  1. No Mautic: Configurações → **Email Settings**.
  2. Nome do remetente e e-mail **idênticos** ao *sender* verificado no SendGrid.
  3. Transporte: **SendGrid API**, não SendGrid SMTP.
- **Por que a API:** sai pela porta HTTP. A maioria dos provedores **bloqueia SMTP** (ele cita DigitalOcean e Hetzner como liberados).
- **Chave:** no SendGrid, em API Keys, crie uma chave com o nome `Mautic`. Full Access para você, Restricted para cliente.
  - Ela aparece **uma vez só**: guarde no gerenciador de senhas ou no segundo cérebro (Evernote, Notion, Obsidian…).
  - Perdeu, crie outra.
  - O campo da chave fica em branco no Mautic depois de salvar. É normal.
- **Regra:** **uma chave por sistema** (Mautic, n8n…). Assim você revoga uma sem derrubar as outras.

#### #F082 — Configurando os Bounces do SendGrid no Mautic
- **Passo a passo:**
  1. No SendGrid: Settings → **Event Webhook** (a conta free permite 1, e basta).
  2. URL: `https://<MAUTIC_DOMINIO>/mailer/sendgrid_api/callback`. O padrão é `/mailer/<transporte>/callback`, e vale para os outros provedores suportados.
  3. Marcar **Unsubscribed, Spam Reports, Bounced e Dropped**.
  4. Não marcar Delivered (volume enorme) nem Opened e Clicked (o Mautic já rastreia).
  5. Não precisa assinar o evento. Salvar.
- **O que significa cada evento:**
  - **Spam report:** o que mais derruba a reputação.
  - **Dropped:** o SendGrid nem tenta, porque já sabe que o endereço é bounce.
  - **Deferred:** greylist; o provedor manda esperar e o SendGrid reenvia sozinho. Explica o "e-mail atrasou" em lançamento.
  - **Processed:** renderização pelo SendGrid; não é usado.
- **Resultado:** o contato ganha borda vermelha (inválido) e o Mautic para de enviar para ele.
- **Avançado:** apontar o webhook para o n8n, tratar lá e repassar ao Mautic (ou montar um tracking próprio).

---

## 3. Checklist para subir a base (Swarm + Portainer + Traefik) do zero

O Swarm, o Portainer e o Traefik foram instalados no módulo 01, fora desta faixa. Este checklist junta o que estas aulas pressupõem e a ordem que elas seguem.

1. **Infra:**
   - VPS manager (`manager01`) e VPS de banco (`banco-de-dados-01`), já criadas com hostname bom.
   - Provedor **com firewall** (Hetzner, DigitalOcean, Vultr; evitar quem não tem).
   - Mínimo dual core.
2. **Swarm** iniciado no manager, com o nó de banco como worker.
3. **Rede overlay única** `network_swarm_public`, conferida em Portainer → Networks.
4. **Traefik** no manager com o resolver do Let's Encrypt (é ele que recebe todo o tráfego).
5. **Portainer**, com serviço e agent no mesmo stack (a exceção ao "um serviço por stack").
6. **DNS no Cloudflare:**
   - Registro do manager (`manager01.<SEU_DOMINIO>`).
   - CNAME `db.<...>` para os bancos.
   - CNAME por aplicação apontando para o manager.
   - Proxy off e comentário em todos.
7. **Firewall do provedor:** abrir 5432, 3306 e 27017 (e 5672 se usar) **só** para os IPs dos nós e do seu PC.
8. **Pasta local por cliente** com os stacks no VS Code, versionados e com backup. O Portainer só recebe cópia.
9. **Bancos no nó de banco** (`node.hostname`), com volume externo e limites de cerca de 1 CPU e 1 GB:
   - Postgres 16-alpine;
   - Percona 8;
   - Mongo 7, se for usar;
   - Redis 7.2-alpine com append only e 2 GB.
10. **Serviços HTTP no manager**, cada um com o fluxo: DNS → aguardar propagação (MXToolbox) → deploy:
    - MinIO, se for usar (dois DNS);
    - RabbitMQ, se for usar (`rmq.`).
11. **Em todo deploy:** logs mostrando "pronto", Stats acompanhando, e o total de limites dos containers abaixo de cerca de 80% da máquina.
12. **Aplicações:**
    - WordPress: exige MySQL e Redis.
    - Mautic: exige MySQL Percona com `sql_mode` vazio.
    - n8n, Chatwoot etc.: criar o banco antes.
13. **Backup** diário das máquinas, principalmente a de banco.

---

## 4. Comandos e conceitos de referência

| Item | Valor / uso |
| ---- | ----------- |
| Hierarquia | stack → serviço → container |
| Chaves de topo do YAML | `version`, `services`, `volumes` (opcional), `networks` (sempre) |
| Nome de serviço | único no Swarm; minúsculas, números e `_`; padrão nome do stack = nome do serviço |
| Hostname dinâmico | `{{.Service.Name}}.{{.Task.Slot}}` (reconstrução) |
| Rede | overlay `network_swarm_public`, `external: true` (antiga: `network_public`) |
| Volume | `nome:/caminho`, repetido no bloco `volumes:` com `external: true` |
| Placement | apps: `node.role == manager`; bancos: `node.hostname == banco-de-dados-01` |
| Resources | `cpus` fracionado; `memory` inteiro em MB; total abaixo de cerca de 80% da máquina |
| Stats do Portainer | 1 CPU = 100%; N CPUs = N×100% |
| Postgres | `postgres:16-alpine`, porta 5432, `max_connections=200`, `/var/lib/postgresql/data`, usuário `postgres` |
| MySQL | `percona:8`, porta 3306, utf8mb4, `sql_mode` vazio, packet 512 MB, `TZ=America/Fortaleza`, `/var/lib/mysql`, usuário `root` |
| MongoDB | `mongo:7`, porta 27017, volumes `/data/db` e `/data/configdb`, `PUID=1000` e `PGID=1000` |
| Redis | `redis:7.2-alpine`, `redis-server --appendonly yes --port 6379`, `/data`, 2 GB, um por aplicação, índice de banco por sistema |
| MinIO | `minio/minio:RELEASE.<data>`, `server /data --console-address ":9001"`, S3 na 9000, console na 9001 |
| RabbitMQ | `rabbitmq:3.12.x-management-alpine`, hostname fixo `rabbitmq`, AMQP 5672, painel 15672, vhost `default`, cookie fixo |
| WordPress | imagem Dockerpress Apache, porta 80, volume `/var/www/html`, atualizar pelo painel |
| Mautic | `mautic/mautic:v4`, porta 80, volume `/var/www/html`, variáveis só na primeira execução (`local.php`), trusted proxies |
| Update do Mautic | `sudo -u www-data php bin/console m:u:f`, depois `m:u:a`, depois `m:u:a --finish` |
| Webhook SendGrid → Mautic | `https://<MAUTIC>/mailer/sendgrid_api/callback`: unsubscribed, spam report, bounced, dropped |
| WP-CLI | `wp help`, `wp plugin install <x> --activate`, `wp plugin deactivate <x>` |
| DNS | CNAME para `manager01`, proxy off, comentário; verificar no MXToolbox (CNAME Lookup) |
| Let's Encrypt | DNS propagado antes do deploy; 15 min de punição por falha, 24 h após 4 falhas |
| Acesso externo aos bancos | porta publicada + firewall por IP + CNAME `db.`; clientes desktop: Compass, Workbench, pgAdmin |
| Redis corrompido | Mounts: remover volume → apagar serviço → apagar volume → redeploy |
| Dimensionar o Mautic | 1 GB de RAM a cada 20 mil contatos; até 50 mil ok; 50 a 100 mil luz amarela; mais de 100 mil máquina dedicada ou RDS |

---

## 5. Ideias-chave

- **O stack original mora no seu PC, versionado e com backup.** O Portainer só recebe cópia. Perder o stack pode significar perder a Encryption Key, e com ela a aplicação.
- **Versão fixa, nunca `latest`.** Nos bancos, trave a *major* (`16-alpine`, `8`, `7`). Nas apps, trave a versão exata e só suba depois de homologar no laboratório.
- **Um serviço por stack, uma rede overlay e um Redis por aplicação.** Postgres e MySQL podem ser compartilhados; o Redis não.
- **Porta publicada é brecha.** Só exponha com firewall liberando IPs específicos e um CNAME `db.` no lugar do IP. Painel web de banco (phpMyAdmin, pgAdmin web) não vai para a internet.
- **DNS primeiro, deploy depois.** O Let's Encrypt pune com 15 minutos por tentativa e 24 h após 4. Confira no MXToolbox antes de colar o stack.
- **Banco você instala e esquece.** Coloque no nó de banco, com limite de recurso, backup diário e sem reinícios bruscos. Suba recurso olhando o Stats, não no chute.
- **WordPress e Mautic são PHP: a aplicação vive no volume.** O WordPress atualiza pelo painel. O Mautic 4 atualiza pela CLI como `www-data`, depois de backup, **nunca pelo botão**. As variáveis de ambiente do Mautic valem só na instalação.
- **Não escale antes da hora.** O Mautic padrão vai até cerca de 100 mil contatos com 1 GB a cada 20 mil. E não venda automação de marketing como brinde.

---

## 6. Duvidoso / datado

- **Versões da gravação (2024):** Postgres 16.3, Percona 8.0.36, Mongo 7.0.9 (8 em beta), Redis 7.2.5, MinIO RELEASE.2024-05-27, RabbitMQ 3.12.14 (4 em beta), Mautic 4.4.9 a 4.4.12. Hoje Mongo 8, RabbitMQ 4, Redis 8 e Mautic 5 ou 6 já são estáveis. Reavalie antes de copiar as tags.
- **Mautic 4 x 5:** ele preferia o 4 até sair um 5.1 estável. No 5 o botão de update some e o update vai pela imagem. Para instalação nova hoje, isso precisa ser revisto.
- **Nome da rede:** `network_public` (cursos antigos) virou `network_swarm_public`. Conferir em stacks herdados.
- **PgBouncer** saiu do nível 1 e ficou para o nível 2.
- **Transcrição incerta, a conferir nos stacks baixados:**
  - os dois parâmetros do Postgres que "desligam a reserva do WAL";
  - a variável que habilita autenticação por senha no Postgres 16;
  - os nomes exatos das variáveis da imagem Dockerpress e do Mautic;
  - os nomes exatos dos labels do Traefik (entrypoint e certresolver).
- **Afirmações a checar:**
  - "a rede overlay do Docker é criptografada": no Swarm, o plano de dados só é criptografado com `--opt encrypted` na criação da rede; o plano de controle sempre é;
  - "o Postgres 16 vem com autenticação por senha desligada".
- **Contabo sem firewall** e os tempos de propagação dos provedores (GoDaddy, Locaweb, Registro.br) são observações dele da época.
- **Preços** (ActiveCampaign de R$ 1 mil a R$ 2 mil para 100 mil contatos; máquina de cerca de R$ 400 para 50 mil) são de 2024.
- **Aulas sem título:** #F064 (acesso ao Postgres) e #F065 (Redis corrompido) vieram sem título no arquivo. Os títulos aqui foram deduzidos do conteúdo.
