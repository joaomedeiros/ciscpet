# Site do CISCPET — ciscpet.fisica.ufrn.br

Site estático gerado com [Hugo](https://gohugo.io). Não há banco de dados, PHP nem painel de administração: o conteúdo são arquivos de texto nesta pasta, e o site publicado é a pasta `public/` gerada pelo Hugo.

## Estrutura

```
hugo.toml                  configuração (título, menu, links do rodapé)
content/_index.md          About us (página inicial)
content/team.md            Team (o conteúdo vem de data/team.yaml)
content/research/          Research: _index.md (visão geral) + uma página por linha de pesquisa
content/publications.md    Publications
content/contact.md         Contact
data/team.yaml             lista da equipe: nome, título, foto
static/images/team/        fotos da equipe
static/images/seismic/     figuras usadas nas páginas
static/css/style.css       estilo visual
layouts/                   templates HTML (raramente precisam ser mexidos)
archive/                   textos em português do site antigo e inventário da migração (não publicados)
```

## Editar conteúdo

Texto das páginas: edite o `.md` correspondente em `content/`. O cabeçalho entre `---` define o título; o resto é Markdown.

Equipe: edite `data/team.yaml`. Para incluir alguém, acrescente um bloco `- name / title / photo` e coloque a foto em `static/images/team/` (retrato, cerca de 180×220 px ou proporção parecida). Para dividir em grupos (Faculty, Postdocs, Students), crie mais de um bloco `group:`.

Publicações: edite `content/publications.md` — um item `- [Título](link) — autores.` sob o ano.

Nova linha de pesquisa: crie `content/research/nome-da-linha.md` com `title` e `weight` no cabeçalho e acrescente a entrada correspondente no menu em `hugo.toml`.

## Gerar e visualizar

Instalar o Hugo (versão *extended*): `brew install hugo` no macOS, ou o binário em https://github.com/gohugoio/hugo/releases.

```
hugo server        # pré-visualização em http://localhost:1313, atualiza ao salvar
hugo --minify      # gera o site final em public/
```

## Publicar

Opção A — servidor da STI/UFRN (arquivos estáticos via SFTP): rode `hugo --minify` e envie o conteúdo de `public/` para a pasta web do servidor. Em `hugo.toml`, `baseURL` já está como `https://ciscpet.fisica.ufrn.br/`.

Opção B — GitHub Pages: suba esta pasta para um repositório no GitHub (branch `main`), ative Pages em *Settings → Pages → Source: GitHub Actions* e o workflow em `.github/workflows/pages.yml` publica a cada push. Para usar o domínio `ciscpet.fisica.ufrn.br`, crie o arquivo `static/CNAME` com esse domínio e peça à STI o registro DNS CNAME apontando para `<usuario>.github.io`.

## Pendências de conteúdo

Ver `archive/INVENTARIO.md`. Em resumo: publicações param em 2019; títulos da equipe são de 2019; a página de contato não tem e-mail; o texto de "Optimization in time and frequency domains" cita "[1]" sem lista de referências.
