# Radar de agentes e LLMs

[Última edição](https://caiosainvallio.github.io/radar-agentes-llms/) · [Arquivo](https://caiosainvallio.github.io/radar-agentes-llms/arquivo/) · [Catálogo](https://caiosainvallio.github.io/radar-agentes-llms/fontes/) · [Atom](https://caiosainvallio.github.io/radar-agentes-llms/feed.xml)

Boletim em português sobre engenharia de agentes, desenvolvimento de software, recuperação de informação, avaliação, operação e inferência de modelos. A curadoria usa IA e remete às fontes originais. Relatos de desempenho incluem as condições disponíveis e os limites da comparação.

## Como funciona

Uma tarefa agendada no ChatGPT pesquisa a semana anterior e prepara uma edição pública nas segundas-feiras. O GitHub Pages processa a branch `main` com Jekyll quando uma edição é gravada. Não há chaves de serviços de IA no site. A pesquisa depende da tarefa agendada e do acesso de escrita dela ao GitHub.

O arquivo [de fontes](_data/fontes.csv) reúne os endereços, o papel editorial e a frequência prevista de consulta. As referências rotativas complementam o núcleo semanal. A consulta ao catálogo é independente da data da edição.

## Publicação

Uma edição corresponde a um único arquivo UTF-8 em `_posts/AAAA-MM-DD-radar.md`. A data no nome corresponde à publicação. O front matter usa `layout: boletim`, `title`, `periodo` e `intro`. Os textos são originais, sem HTML. Abra com `## Resumo executivo` e até três oportunidades práticas para o ambiente de desenvolvimento, os agentes em produção e a engenharia de software com skills. Use `## O que há de novo` para as notícias, inclusive inovações fora das ferramentas habituais. Cada item traz subtítulo `###`, classificação, data, efeito prático e link HTTPS direto. A [edição piloto](_posts/2026-12-18-radar.md) exemplifica a estrutura.

A capa, o arquivo e o feed são gerados a partir dos posts. O endereço permanente segue `/radar-agentes-llms/edicoes/AAAA-MM-DD/`. Quando uma fonte muda, atualize o CSV e confira o filtro em Fontes.

## Validação

Rode `python3 verificar.py` para validar o catálogo e a estrutura dos boletins. Para visualizar com a configuração do GitHub Pages, use Jekyll com o projeto servido em `/radar-agentes-llms/`.
