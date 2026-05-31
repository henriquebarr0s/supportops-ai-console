# Guia de Setup, Loom e GitHub

## Onde paramos

O projeto esta em formato de mockup funcional para a Zaigo. Ele demonstra um sistema multiagente para suporte de uma empresa SaaS ficticia, a Nimbus Analytics.

O que ja existe:

- console em browser com fila, metricas, workbench e trace dos agentes;
- demo deterministica em Python (`demo.py`);
- versao CrewAI opcional (`main.py`);
- backend FastAPI em `backend/`;
- schema Supabase em `database/`;
- evals em `evals/`;
- documentacao de arquitetura, briefing e roteiro de Loom.

## Estado do Python

O comando `python --version` ainda nao esta funcionando. O Windows esta chamando este arquivo:

```text
C:\Users\Henrique\AppData\Local\Microsoft\WindowsApps\python.exe
```

Esse normalmente e o atalho da Microsoft Store, nao uma instalacao real do Python.

Como corrigir:

1. Abra `Settings > Apps > Advanced app settings > App execution aliases`.
2. Desative os aliases `python.exe` e `python3.exe`.
3. Instale o Python pelo site oficial: `https://www.python.org/downloads/windows/`.
4. Durante a instalacao, marque `Add python.exe to PATH`.
5. Feche e abra o terminal de novo.
6. Rode:

```bash
python --version
pip --version
```

Depois disso, os comandos do projeto devem funcionar:

```bash
python demo.py
pip install -r requirements.txt
uvicorn backend.app:app --reload
```

## Como conduzir o Loom

Tempo alvo: 5 a 7 minutos.

1. Abra `index.html` no navegador.
2. Comece na aba `Overview`.
3. Fale o problema: tickets repetitivos, incidentes urgentes misturados e escalacoes pobres.
4. Abra `Ticket Queue` e mostre que o sistema classifica e prioriza a fila.
5. Abra `Agent Workbench` e rode primeiro um ticket simples.
6. Rode depois um ticket urgente ou de seguranca.
7. Abra `Agent Demo` e explique cada agente por input, action e output.
8. Abra `Architecture` e fale de identity, memory, context, action e orchestration.
9. Abra `Backend` e explique FastAPI, orchestrator, Supabase, evals e integracoes.
10. Use `Executive Review` como material visivel para o avaliador. Nao use textos do tipo "say this" dentro da tela compartilhada.

Frase principal:

```text
The goal is not AI chat. It is controlled support automation with traceability.
```

Ponto forte para Zaigo:

```text
Zaigo's value is turning an ambiguous operational workflow into a scoped, inspectable, measurable AI implementation.
```

## Como usar notas sem aparecer no Loom

Melhor configuracao:

1. Compartilhe apenas a aba ou janela do navegador com `index.html`.
2. Abra `docs/presenter_notes.md` em outra janela que nao esteja sendo compartilhada.
3. Se tiver segundo monitor, deixe as notas nele.
4. Se nao tiver, deixe as notas no celular ou impressas.
5. Dentro do software, mostre apenas `Executive Review`, porque ele parece um material real de cliente.

## Git local

Git e o historico local do projeto. Ele salva snapshots chamados commits.

Estado atual:

- o repositorio Git ja existe;
- os arquivos foram adicionados ao stage;
- ainda falta criar o primeiro commit.

Antes do commit, configure seu nome e e-mail no repositorio:

```bash
git config user.name "Seu Nome"
git config user.email "seu-email-do-github@example.com"
```

Depois crie o commit:

```bash
git commit -m "Initial Zaigo support agents mockup"
```

## GitHub

GitHub e onde o repositorio fica online para compartilhar.

Opção simples pelo site:

1. Entre em `https://github.com/new`.
2. Nome sugerido: `zaigo-supportops-ai-console`.
3. Deixe como public ou private.
4. Nao marque README, `.gitignore` ou license, porque o projeto ja tem arquivos.
5. Crie o repositorio.
6. Copie a URL HTTPS do repositorio.
7. No terminal, rode:

```bash
git branch -M main
git remote add origin https://github.com/SEU-USUARIO/zaigo-supportops-ai-console.git
git push -u origin main
```

Se preferir usar GitHub CLI, instale `gh`, autentique e rode:

```bash
gh auth login
gh repo create zaigo-supportops-ai-console --private --source=. --remote=origin --push
```
