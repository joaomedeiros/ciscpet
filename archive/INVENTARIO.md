# Inventário do site atual — ciscpet.fisica.ufrn.br (10/12/2026)

## Plataforma atual
Joomla 4/5 (template Cassiopeia), servido de `/var/www/html/ciscpet.fisica.ufrn.br/site/` — o mesmo caminho da hospedagem provisória no `durin.info.ufrn.br`, ou seja, o DNS já aponta para o durin. O painel `/administrator/` abre, mas exibe warnings de PHP (LanguageHelper.php). O host `durin.info.ufrn.br` não resolve de fora da rede da UFRN.

## Páginas (9 textos distintos; o resto é duplicata ou tradução)

| Página | PT | EN | Gravado em |
|---|---|---|---|
| Sobre nós / About us | /index.php/pt/ | /index.php/en/ | content/_index.md (EN), content/pt/apresentacao.md (PT) |
| Equipe / Team | /index.php/pt/home | /index.php/en/team | content/team.md (idêntica nos dois idiomas) |
| Pesquisa – visão geral | /index.php/pt/pesquisa (= /visao-geral) | não existe em EN | content/pt/pesquisa.md |
| FWI – Derivative-Free Optimization | /pt/pesquisa/fwi-derivative-free-optimization | /en/research (= /en/research/derivative-free-optimization) | content/research/derivative-free-optimization.md |
| FWI – Entropic Methods | /pt/pesquisa/entropia | /en/research/fwi-entropic-methods | content/research/entropic-methods.md |
| FWI – Time/frequency optimization | /pt/pesquisa/fwioptm | /en/research/fwi-optimization-in-time-and-in-frequency-domains | content/research/time-frequency-optimization.md |
| Publicações / Publications | /index.php/pt/publicacoes | /index.php/en/publications | content/publications.md (idêntica nos dois idiomas; última entrada 2019) |
| Contato / Contact | /index.php/pt/contato | /index.php/en/contact | content/contact.md |

Não há notícias, eventos, PDFs hospedados localmente nem formulários.

## Imagens a recuperar
- Logo: https://ciscpet.fisica.ufrn.br/images/logo.png (texto "CISCPET", verde + amarelo, fundo transparente sobre cabeçalho azul-escuro/roxo)
- Rodapé: https://ciscpet.fisica.ufrn.br/images/ciscpet/apoios/ufrn.png e .../apoios/dfte-logo-300x126.jpg
- Fotos da equipe com arquivo próprio (4): https://ciscpet.fisica.ufrn.br/images/ciscpet/equipe/{liacir.resized,joao.resized,gilberto,joaquim.resized}.png
- Fotos da equipe embutidas em base64 no HTML (7): Hugo, Sérgio, Carlos, João Paulo, Pedro, Edwin, Marcos — só recuperáveis baixando o HTML da página /index.php/en/team (ou via SFTP, na pasta images/ do Joomla, se os originais ainda existirem lá)
- Favicon: /media/system/images/favicon.ico (padrão do Joomla, não é do CISCPET)

Nenhuma dessas imagens foi baixada ainda: o ambiente de trabalho não tem acesso de rede a ciscpet.fisica.ufrn.br (ver referencia-visual-equipe.jpg para a aparência atual).

## Visual atual (para o tema novo)
Cabeçalho em gradiente azul-escuro → roxo com o logo CISCPET e menu horizontal (Sobre Nós, Equipe, Pesquisa ▾, Publicações, Contato) e bandeiras de idioma à direita; conteúdo em fundo branco, fonte sans-serif; equipe em grade de 3 colunas (foto, nome, título); rodapé no mesmo gradiente com logos UFRN e DFTE e os links UFRN / CCET / Departamento de Física.

## Pendências de conteúdo (decisões do Joao)
1. Site só em inglês (decidido em 10/12/2026). Manter ou não uma página curta em português?
2. Publicações param em 2019 — atualizar com 2020–2026.
3. Equipe: nomes/títulos de 2019 (Sérgio ainda como "Ph.D. student" etc.) — revisar.
4. Contato não tem e-mail — incluir?
5. Texto de "Optimization in time and frequency" cita "[1]" sem lista de referências.
