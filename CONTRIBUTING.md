# Como contribuir

## Primeiro uso

1. Instale o [Git](https://git-scm.com/downloads) e o [uv](https://docs.astral.sh/uv/getting-started/installation/). O uv instala o Python e os pacotes do projeto.

   Mac e Linux:

   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

   Windows (PowerShell):

   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

   Feche e abra o terminal depois da instalação.

2. Clone o repositório e monte o ambiente:

   ```bash
   git clone https://github.com/MarlaLimaS/CidadesXDataCenter-challenge1.git
   cd CidadesXDataCenter-challenge1
   uv sync
   uv run pre-commit install
   ```

3. Confira se está tudo certo:

   ```bash
   uv run pytest
   ```

No VS Code, aceite as extensões recomendadas e escolha o ambiente `.venv` como interpretador Python e como kernel dos notebooks. Para usar o navegador, execute `uv run jupyter lab`.

## Fluxo de trabalho

Ninguém envia código direto para a `main`. Cada tarefa tem a própria branch.

1. Atualize a `main` e o ambiente:

   ```bash
   git switch main
   git pull
   uv sync
   ```

2. Crie uma branch com um nome que descreva a tarefa:

   ```bash
   git switch -c coleta-dados-ibge
   ```

3. Faça as alterações e o commit:

   ```bash
   git add caminho/do/arquivo
   git commit -m "Adiciona coleta de população do IBGE"
   ```

   O commit passa por verificações automáticas. Se o Ruff corrigir algum arquivo, o commit é interrompido: repita o `git add` e o `git commit`.

4. Envie a branch e abra um pull request no GitHub:

   ```bash
   git push -u origin coleta-dados-ibge
   ```

5. Peça a revisão de outra pessoa. Com a aprovação e os testes passando, faça o merge.

## Pacotes

Para adicionar um pacote, use `uv add`, não `pip install`:

```bash
uv add nome-do-pacote
```

Inclua `pyproject.toml` e `uv.lock` no commit. Os colegas recebem o pacote com `git pull` e `uv sync`.

## Dados

- `data/raw/` vai para o Git. Nunca edite um arquivo original; faça as correções em `src/data/limpeza.py`.
- Ao adicionar uma base, registre link, data de acesso e licença em `docs/fontes_de_dados.md`.
- Arquivos acima de 50 MB são bloqueados. Fale com a equipe antes de enviar uma base maior: um arquivo grande continua no histórico do Git mesmo depois de apagado.
- `data/interim/` não vai para o Git. Gere os arquivos executando os notebooks.
- Não envie senhas, chaves de API nem dados pessoais. Guarde credenciais em um arquivo `.env`, que o Git ignora.

## Notebooks

- As saídas e os gráficos vão para o Git. Antes do commit, use "Restart Kernel and Run All" para que reflitam o código atual.
- Uma pessoa por notebook de cada vez. Conflitos em notebooks são difíceis de resolver, então combine com a equipe antes de editar.
- Coloque em `src/data/` as funções usadas em mais de um notebook.
