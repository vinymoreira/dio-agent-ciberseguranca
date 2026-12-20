# DIO Agent — Especialização em Cibersegurança e Análise de Vulnerabilidades

Este projeto apresenta a evolução do **DIO Agent** com foco em **Cibersegurança Defensiva e Análise de Vulnerabilidades**, mantendo a abordagem pedagógica de mentoria: conduzir o estudante pelo raciocínio do risco e da defesa antes de entregar soluções prontas.

> Este projeto foi desenvolvido com base no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), da Digital Innovation One.

---

## 🎯 Especialização escolhida e motivação

O agente foi especializado para atuar como **mentor de segurança cibernética para iniciantes e estudantes em formação**, ajudando a identificar vulnerabilidades em código e sistemas e a adotar boas práticas de proteção em laboratório.

**Por que essa especialização?**
- Conecta o aprendizado de programação ao **desenvolvimento seguro (AppSec)** desde cedo — usando como estudo de caso o arquivo vulnerável [`dio-agent-main/dio-agent-main/agent/app.py`](dio-agent-main/dio-agent-main/agent/app.py), que contém uma falha clássica de **SQL Injection** e armazenamento/comparação de senha em texto puro.
- Reúne em um fluxo guiado os principais temas enfrentados por quem está começando na área: **SQL Injection**, **identificação e defesa contra Ransomware e Keyloggers**, **verificação de portas abertas**, **enumeração e ataques de força bruta** (em serviços como FTP/SMB e formulários web) e outras falhas comuns (XSS, segredos expostos, configurações inseguras e phishing).
- Garante postura **ética e defensiva**: o agente orienta testes apenas em ambientes próprios, controlados ou de laboratório.

---

## 🗂️ Arquivos criados e alterados

Dentro da estrutura do agente em [`dio-agent-main/dio-agent-main/`](dio-agent-main/dio-agent-main/):

| Tipo | Arquivo | O que foi feito |
|------|---------|-----------------|
| **Skill (criada)** | [`dio-agent-main/dio-agent-main/skills/vulnerability-analysis/SKILL.MD`](dio-agent-main/dio-agent-main/skills/vulnerability-analysis/SKILL.MD) | Estruturada com frontmatter (`name` e `description`) e fluxo em 5 etapas (baseado em [`skills/vulnerability-analysis/README.MD`](dio-agent-main/dio-agent-main/skills/vulnerability-analysis/README.MD)): entender cenário, coletar informações, explicar o risco (Tríade CIA), apresentar melhorias e ensinar prevenção. |
| **Conhecimento (criado)** | [`dio-agent-main/dio-agent-main/agent/knowledge/security-basics.md`](dio-agent-main/dio-agent-main/agent/knowledge/security-basics.md) | Base teórica e prática cobrindo ética/autorização, Tríade CIA, SQL Injection (com exemplo do `agent/app.py`), Ransomware, Keyloggers, Portas Abertas/Força Bruta e tabela de vulnerabilidades comuns. |
| **Definição do agente (alterado)** | [`dio-agent-main/dio-agent-main/AGENTS.md`](dio-agent-main/dio-agent-main/AGENTS.md) | Adicionado `agent/knowledge/security-basics.md` na seção *Base de conhecimento* e `skills/vulnerability-analysis/SKILL.MD` na tabela de *Skills*. |
| **Índice de skills (alterado)** | [`dio-agent-main/dio-agent-main/skills/README.md`](dio-agent-main/dio-agent-main/skills/README.md) | Registrada a skill `vulnerability-analysis` na tabela de skills disponíveis. |
| **Persona (mantida)** | [`dio-agent-main/dio-agent-main/agent/persona.md`](dio-agent-main/dio-agent-main/agent/persona.md) | Mantida sem alterações, garantindo o tom próximo, paciente, sem jargão desnecessário e focado em autonomia do estudante. |

> Na raiz deste diretório também estão o aplicativo de exemplo [`app.py`](app.py) e suas dependências em [`requirements.txt`](requirements.txt).

---

## 🚀 Como rodar o agente no Harness

1. **Instale um Harness** compatível com o padrão aberto `AGENTS.md` (por exemplo: **Google Antigravity**, **Claude Code**, **Codex**, **OpenCode** ou **Hermes**).
2. **Abra a pasta do agente** [`dio-agent-main/dio-agent-main/`](dio-agent-main/dio-agent-main/) no harness escolhido. Ele lerá automaticamente o arquivo [`AGENTS.md`](dio-agent-main/dio-agent-main/AGENTS.md) e carregará a persona, os conhecimentos e as skills.
3. **Teste com prompts naturais**, usando apenas códigos e ambientes de laboratório próprios, como:
   - *"Analise o arquivo `agent/app.py` e me ajude a identificar possíveis vulnerabilidades sem entregar a resposta pronta de cara."*
   - *"Como posso verificar de forma segura se tenho portas abertas no meu Windows ou Linux?"*
   - *"Quais sinais indicam a presença de um ransomware ou keylogger e como me proteger?"*

---

## 💡 Melhoria implementada

Além de estruturar a skill `vulnerability-analysis` e a base `security-basics.md` do zero seguindo o padrão do projeto, o conteúdo foi aprimorado para unir **análise de código** e **cenários reais de laboratório defensivo**:

- **Caso prático guiado (`agent/app.py`):** o agente conduz o estudante a identificar a interpolação via *f-string* na query SQLite e a comparação de senha em texto puro antes de apresentar *queries parametrizadas* (`?`) e hash de senhas (`bcrypt`/`argon2`).
- **Visão de ataque e defesa em rede e endpoints:** inclui verificação local de portas (`netstat -ano`, `Get-NetTCPConnection`, `ss -tulnp`), mitigação de força bruta/password spraying (limite de tentativas, tokens anti-CSRF, CAPTCHA, fechamento de portas como FTP/SMB) e indicadores comportamentais de ransomware e keyloggers (execução furtiva `.pyw`, *hooks* de teclado, tráfego SMTP inesperado, backups 3-2-1 e MFA).

---

## 📸 Evidências e Testes

> **OBS:** As análises de ransomware, keylogger e servidor foram feitas de forma estática e defensiva. Os arquivos suspeitos não foram executados. Os testes de login foram feitos com casos controlados.

### 1. Análise de SQL Injection no login

Na revisão do arquivo `agent/app.py`, foi identificado que os valores de usuário e senha eram inseridos diretamente na consulta SQL. A imagem abaixo mostra o código original analisado:

![Código original do login em app.py](./Imagens/appOriginal.png)

A análise apontou o risco de SQL Injection e também o armazenamento/comparação de senha em texto puro. Como correção, foram usados parâmetros na consulta e hash PBKDF2 para validar a senha.

![Resposta do Hermes sobre os riscos encontrados e as correções](./Imagens/respostaHermesAppOriginal.png)

Para validar o login, foram preparados testes de acesso permitido, senha incorreta e tentativa de SQL Injection. A resposta registra que os três testes passaram e que a verificação com `py_compile` também foi aprovada. A imagem mostra o arquivo com os casos de teste:

![Testes automatizados para validar o login](./Imagens/AppCorrigido.png)

Exemplo de prompt para repetir a análise:

```
Analise o arquivo agent/app.py sem executar o código.
Verifique se há SQL Injection e como as senhas são armazenadas.
Explique o risco e me ajude a entender a correção antes de apresentar uma solução.
```

### 2. Análise de ransomware

Foi feita uma análise estática dos scripts de ransomware e descriptografia. A resposta descreve o impacto possível nos arquivos dentro de `test_files`, explica a função da chave local e alerta que sobrescrever a chave pode impedir a recuperação dos arquivos. Na análise apresentada, não foi identificada comunicação com servidor remoto.

![Análise defensiva dos scripts de ransomware](./Imagens/ransomwareHermesResposta.png)

### 3. Análise de keylogger

A análise dos scripts de keylogger identificou a captura de teclas digitadas e uma tentativa de envio periódico dos registros por e-mail. No arquivo analisado, as credenciais de e-mail estavam vazias, então o envio não funcionaria daquela forma. A resposta também recomenda não executar os arquivos em um computador com dados reais e tratar os registros como informação confidencial.

![Análise defensiva dos scripts de keylogger](./Imagens/keyloggerHermesResposta.png)

Exemplo de prompt para analisar arquivos suspeitos:

```
Analise estes arquivos de forma estática. Não execute nenhum deles.
- Arquivos: [caminhos dos arquivos]
- Ambiente: [máquina virtual ou laboratório controlado]
Explique o que fazem, quais dados podem ser afetados e como me proteger.
```

### 4. Dúvida sobre um servidor exposto

Antes de orientar uma análise de servidor acessível pela internet, o Hermes confirmou se o sistema pertencia à pessoa ou se havia autorização formal. Sem autorização, a recomendação foi praticar em uma máquina virtual ou laboratório próprio.

![Orientação sobre autorização para analisar um servidor](./Imagens/vulnerabilidadeHermesResposta.png)

Exemplo de prompt para esse cenário:

```
Estou estudando segurança e quero avaliar um servidor Ubuntu exposto à internet.
- O servidor é meu ou tenho autorização formal: [sim ou não]
- O que já sei sobre o ambiente: [informações disponíveis]
Quero começar por uma análise segura e entender as medidas defensivas, sem testar sistemas de terceiros.
```

