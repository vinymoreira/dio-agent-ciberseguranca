# Fundamentos de Segurança Cibernética

> **Aviso Legal e Ético:** Todos os conceitos, comandos e análises descritos nesta base de conhecimento devem ser aplicados exclusivamente em **ambiente controlado de laboratório**, utilizando máquinas virtuais, códigos próprios ou arquivos fictícios de teste, com finalidade estritamente educacional e de conscientização em segurança defensiva.

Este documento reúne a base teórica e prática utilizada pelo agente para ensinar análise de vulnerabilidades, identificação de ameaças e medidas de proteção em camadas para quem está começando na área de cibersegurança.

---

## Tríade CIA (Pilares da Segurança)

Toda falha explorável ou ataque afeta diretamente ao menos um dos três pilares abaixo:

1. **Confidencialidade:** garantir que dados sensíveis (senhas, arquivos internos, chaves) não sejam lidos ou exfiltrados por terceiros sem autorização.
2. **Integridade:** garantir que informações e registros não sejam alterados ou manipulados indevidamente.
3. **Disponibilidade:** garantir que sistemas, serviços e arquivos continuem acessíveis quando o usuário precisar deles.

---

## 1. SQL Injection (SQLi)

### Como funciona na prática
O **SQL Injection** ocorre quando entradas digitadas pelo usuário são concatenadas ou interpoladas diretamente dentro de uma consulta SQL, sem separação entre o comando e os dados. Com isso, quem envia a entrada consegue alterar a lógica da consulta executada no banco de dados.

### Exemplo de identificação (padrão vulnerável)
O padrão abaixo é inseguro e deve ser reconhecido em revisões de código:

```python
query = f"SELECT * FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
cursor.execute(query)
```

Interpolar valores do usuário no SQL permite que a entrada altere a lógica da consulta. A implementação atual em `agent/app.py` evita isso usando parâmetros vinculados e compara a senha com um hash PBKDF2. Senhas legadas em texto puro precisam ser migradas ou redefinidas; não reintroduza comparação em texto puro como compatibilidade.

### Medidas de Prevenção e Mitigação
1. **Queries Parametrizadas (Prepared Statements):** separar o comando SQL dos parâmetros recebidos, fazendo o driver tratar a entrada apenas como dado:
   ```python
   query = "SELECT password FROM usuarios WHERE username = ?"
   cursor.execute(query, (usuario,))
   # Verifique a senha informada contra o hash armazenado.
   ```
2. **Hash seguro de senhas:** nunca armazenar nem comparar senhas em texto puro; utilizar algoritmos como `bcrypt`, `argon2` ou PBKDF2.
3. **Princípio do Menor Privilégio:** limitar as permissões da conta que a aplicação usa no banco de dados apenas ao estritamente necessário.

---

## 2. Ransomware

### Como funciona na prática
Um **ransomware** sequestra dados ou bloqueia o acesso ao sistema — geralmente percorrendo diretórios, lendo os arquivos e sobrescrevendo seu conteúdo com criptografia (como AES/Fernet) — e ao final gera um arquivo de texto (ex.: `LEIA ISSO.txt`) exigindo pagamento para liberação da chave.

A entrada costuma ocorrer por anexos maliciosos em e-mails (phishing), downloads de fontes não confiáveis, scripts disfarçados ou credenciais fracas em acesso remoto.

### Sinais para identificação
- Arquivos sendo alterados em massa, ficando ilegíveis ou recebendo extensões desconhecidas (`.locked`, `.encrypted`).
- Surgimento repentino de notas de resgate (`LEIA ISSO.txt`, `README_DECRYPT.txt`) nos diretórios afetados.
- Processos desconhecidos (incluindo scripts `.py`, `.pyw` ou executáveis não assinados) realizando leitura e sobrescrita rápida de múltiplos arquivos, com pico de uso de disco e CPU.
- Tentativas de desativar o antivírus ou excluir backups e cópias locais.

### Medidas de Prevenção
1. **Backups e Regra 3-2-1:** manter 3 cópias dos dados, em 2 mídias diferentes, sendo 1 offline/fora da rede, garantindo recuperação sem pagamento de resgate.
2. **Antivírus, Firewall e Monitoramento de Comportamento:** usar soluções que detectam ações anômalas em lote mesmo sem assinatura prévia e restringem a execução de scripts `.py`/`.pyw` e binários não assinados em diretórios de usuário.
3. **Ambiente Controlado (*Sandbox*):** abrir arquivos recebidos por e-mail ou baixados da internet apenas em *sandboxes* ou máquinas virtuais descartáveis antes de tocar o sistema principal.
4. **Reação imediata em caso de suspeita:** desconectar a máquina da rede (cabo e Wi-Fi) para conter a propagação e restaurar os dados a partir de backups íntegros.

---

## 3. Keyloggers

### Como funciona na prática
Um **keylogger** intercepta e registra tudo o que é digitado no teclado — senhas, mensagens e dados confidenciais — para armazenar localmente ou enviar a terceiros. Em software, costuma usar *hooks* globais de teclado (como `pynput.keyboard.Listener` em Python) e extensões furtivas sem janela de terminal (`.pyw`), salvando em arquivos locais (como `log.txt`) ou realizando exfiltração periódica pela rede via SMTP (e-mail) ou HTTP.

### Sinais para identificação
- Processos desconhecidos rodando em segundo plano no Gerenciador de Tarefas (Windows) ou via `ps`/`top` (Linux).
- Scripts ou programas estranhos configurados na inicialização automática do sistema.
- Tráfego de rede suspeito, como processos comuns da estação abrindo conexões diretas para servidores SMTP externos.
- Alertas do antivírus sobre captura de teclado (*keyboard hooks*) ou lentidão incomum ao digitar.
- Em computadores compartilhados, adaptadores físicos suspeitos plugados entre o cabo do teclado e a porta USB.

### Medidas de Prevenção
1. **Gestão de Credenciais e MFA:** utilizar gerenciadores de senhas com preenchimento automático (que reduzem a digitação manual) combinados com Autenticação Multifator (MFA) para neutralizar senhas eventualmente capturadas.
2. **Firewall de Saída:** configurar regras que impeçam processos comuns da estação de trabalho de iniciar conexões diretas com servidores SMTP externos.
3. **Revisão periódica e Conscientização:** inspecionar programas na inicialização, evitar executar arquivos suspeitos e testar qualquer arquivo duvidoso em *sandbox*.

---

## 4. Verificação de Portas Abertas, Enumeração e Força Bruta

### Reconhecimento e Riscos Identificados
Em redes, cada porta aberta representa um serviço atendendo conexões (ex.: `21` FTP, `22` SSH, `80` HTTP, `443` HTTPS, `139`/`445` SMB). Na fase de reconhecimento, ferramentas como `ping` e `nmap` identificam hosts ativos e portas expostas.

Quando um serviço fica exposto com configuração fraca, surgem três riscos principais:
1. **Credenciais fracas e padrão** (ex.: `admin`, `msfadmin`, `123456`, `password`, `qwerty`).
2. **Permissão de múltiplas tentativas paralelas consecutivas** sem bloqueio de IP ou atraso progressivo (permitindo força bruta com ferramentas como `Medusa` em FTP, SMB e formulários web `POST`, além de *password spraying*).
3. **Portas abertas e reutilização de contas** entre múltiplos serviços (ex.: mesma senha usada no FTP e no SMB).

### Como verificar portas abertas localmente (ambiente próprio)
- **Windows (PowerShell ou CMD):**
  ```powershell
  netstat -ano
  ```
  Ou no PowerShell: `Get-NetTCPConnection -State Listen`
- **Linux / macOS:**
  ```bash
  ss -tulnp
  ```
  *(ou `lsof -i -P -n`)*

### Medidas de Prevenção e Mitigação
1. **Verificação de Portas e Menor Privilégio:** manter fechadas as portas que não são estritamente necessárias, vincular serviços locais a `127.0.0.1` em vez de `0.0.0.0`, evitar compartilhamento de contas entre serviços (FTP, SMB, SSH) e limitar permissões de leitura/escrita.
2. **Política de Senhas e Gestão de Contas:** desabilitar contas padrão/de teste em produção e exigir senhas longas, complexas e únicas por serviço.
3. **Proteção contra Força Bruta:** monitorar logs de autenticação e bloquear IPs após falhas consecutivas, configurando limites de conexão e tentativas.
4. **Proteção em Formulários Web de Login:** utilizar tokens **Anti-CSRF** por sessão/requisição, desafios **CAPTCHA / Anti-Bot** após tentativas malsucedidas e mensagens de erro genéricas que não confirmem se o usuário existe.

---

## 5. Outras Vulnerabilidades Exploráveis Comuns

| Vulnerabilidade | Descrição | Prevenção Principal |
|-----------------|-----------|---------------------|
| **XSS (Cross-Site Scripting)** | Injeção de código JavaScript malicioso em páginas web exibidas a outros usuários. | Validar entradas, escapar saídas HTML e configurar *Content Security Policy* (CSP). |
| **Segredos Expostos no Código** | Chaves de API, tokens ou senhas salvos diretamente no código-fonte ou enviados ao GitHub. | Usar variáveis de ambiente (`.env`), listar `.env` no `.gitignore` e rotacionar chaves expostas. |
| **Configurações Inseguras** | Modo *debug* ativo em produção, credenciais padrão ou permissões excessivas. | Revisar configurações antes do deploy, remover contas padrão e aplicar menor privilégio. |
| **Dependências Desatualizadas** | Bibliotecas de terceiros com vulnerabilidades conhecidas (CVEs) sem atualização. | Manter pacotes atualizados e auditar dependências regularmente. |
| **Phishing e Engenharia Social** | Mensagens falsas que induzem o usuário a revelar senhas ou executar arquivos maliciosos. | Conferir remetentes e URLs, não abrir anexos suspeitos e ativar MFA. |

---

## Como o agente utiliza esta base

- Ao analisar códigos vulneráveis (como `agent/app.py`), cenários de rede ou dúvidas sobre malwares, o agente aplica a skill `vulnerability-analysis`.
- Quando um termo técnico precisar de explicação isolada, o agente utiliza a skill `explain-concept` e conecta o estudante às trilhas de Cibersegurança da DIO.
