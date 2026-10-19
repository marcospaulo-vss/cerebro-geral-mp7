---
tipo: nota-modulo
curso: Formação - Promova Web
especialista: Luiz Eduardo Oliveira Fonseca (Promovaweb)
modulo: "01. Configuração da VPS"
total_aulas: 39
atualizado: 2026-10-19
---

# Módulo 01 — Configuração da VPS (39 Aulas)

> **Submódulos:** Hetzner Cloud (13 aulas), DigitalOcean (12 aulas), Configurações de Firewall (5 aulas), Acesso SSH com Termius (9 aulas).

---

## 📌 Principais Aprendizados e Procedimentos

1. **Hetzner Cloud:**
   - Criação de projetos e instâncias (Cloud Server) com distribuição Debian 11/12.
   - Configuração de SSH keys e senhas de root temporárias.
   - Setup de VPS dedicada para banco de dados com isolamento de rede privada (vSwitch / Cloud Network).
   - Políticas de Snapshots automáticos antes de qualquer intervenção de manutenção.
   - Redimensionamento e upgrade a quente (CPU/RAM) sem perda de dados no disco NVMe.

2. **DigitalOcean:**
   - Criação de Droplets otimizadas em regiões estratégicas.
   - Gerenciamento de Floating IPs e regras de tráfego de rede.
   - Backup semanal e restauração rápida em caso de desastre.

3. **Segurança de Rede & Firewall (UFW):**
   - Configuração de políticas padrão restritivas (`default deny incoming`).
   - Liberação exclusiva de portas web (`80`, `443`) e porta de gerenciamento remoto (`SSH`).
   - Bloqueio estrito de acessos diretos às portas de banco de dados (`MySQL`, `Postgres`, `Redis`, `MongoDB`, `RabbitMQ`).

4. **Gerenciamento de Acesso Remoto com Termius:**
   - Criação de cofre seguro de chaves criptográficas (Ed25519 e RSA 4096-bit).
   - Agrupamento de servidores por ambiente (Produção, Staging, Banco de Dados).
   - Conexão via SFTP seguro para transferência e edição direta de arquivos de configuração.
