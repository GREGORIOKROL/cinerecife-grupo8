# 🎬 CineRecife — Sistema de Gestão de Cinema

Projeto da disciplina Laboratório de Programação 2026.2 — Profª Rafaella Matos.

## Grupo 8

| Integrante | Matrícula | Usuário GitHub | Funções para estudo (sugestão) |
|---|---|---|---|
| Abner Souza de Barros | 255307 | 07souzazx | `exibir_menu()`, `executar()` |
| Gregório Luis Brito Krol | 255672 | GREGORIOKROL | `buscar_filme()`, `listar_filmes()`, `cadastrar_filme()` |
| Joao Vitor Viana | 255037 | jvvianaa | `remover_filme()`, `filmes_por_genero()`, `cancelar_venda()` |
| Gabriel Melo Gaioso | 256281 | gabrielchristo1 | `validar_idade()`, `calcular_preco()`, `vender_ingresso()` |
| Arthur Veras de Lemos | 257536 | ARTHURVLEMOS | `ler_inteiro()`, `ler_texto()`, `ler_opcao()`, `vender_bomboniere()`, `gerar_relatorio()` |

- Líder: Abner Souza de Barros
- Variante: 6–7.
- Número do grupo: 8

A divisão acima é uma sugestão para estudo, não uma declaração de autoria ou contribuição efetiva.

## Sobre o sistema

O CineRecife é um sistema de gerenciamento de cinema desenvolvido em Python, com interface pelo terminal. Permite consultar e cadastrar filmes, controlar sessões e assentos, realizar e cancelar vendas de ingressos e acompanhar a arrecadação. Também inclui uma bomboniere com controle de estoque e desconto de combo.

## Variante

- Final da matrícula do líder informado: 7.

| Regra | Valor |
|---|---|
| Ingresso inteiro | R$ 35,00 |
| Meia-entrada | R$ 17,50 |
| Dia promocional | Quinta-feira |
| Desconto promocional | 15% |
| Capacidade por sessão | 60 assentos |
| Assentos preferenciais | 1 a 5 |
| Gênero do filme extra | Romance |
| Filme extra | Encontro no Recife Antigo |

## Como executar

1. Tenha o Python 3 instalado ou utilize um ambiente online compatível.
2. Baixe o arquivo `cinerecife.py`.
3. Abra o terminal na pasta do arquivo.
4. Execute:

```bash
python cinerecife.py
```

5. Informe o dia da semana e escolha uma opção do menu.

## Funcionalidades

Funcionalidades identificadas no código de referência (não constitui certificação de testes completos):

- [x] Listar filmes em ordem alfabética.
- [x] Cadastrar filmes.
- [x] Remover filmes sem vendas registradas.
- [x] Buscar filmes por gênero.
- [x] Vender ingressos com validação de idade e assento.
- [x] Aplicar meia-entrada e desconto promocional.
- [x] Cancelar vendas e liberar assentos.
- [x] Gerar relatório da bilheteria.
- [x] Vender produtos na bomboniere com controle de estoque.
- [x] Aplicar desconto de 10% quando o carrinho contém pipoca e refrigerante.
- [x] Exibir resumo financeiro ao sair.

## Estruturas de dados utilizadas

- **Listas:** armazenam filmes, vendas, itens do carrinho e integrantes.
- **Tuplas:** representam horários das sessões e classificações válidas.
- **Sets:** registram os assentos ocupados sem repetição e permitem identificar gêneros e produtos do combo.
- **Dicionários:** organizam os dados de filmes, vendas e produtos, incluindo estruturas aninhadas para sessões e estoques.
- **List comprehension:** gera assentos livres e auxilia nos cálculos e contagens.
- **Lambda:** utilizada com `sorted()` para ordenar filmes, `filter()` para buscar gêneros e `map()` para simular reajustes.

## Como funciona cada parte

Os tópicos abaixo são um roteiro de estudo. Cada integrante deverá escrever pessoalmente sua explicação e registrar decisões que realmente tomou, caso utilize esta estrutura em um trabalho próprio.

### Abner Souza de Barros — Menu e execução

Analisar como as opções são exibidas no menu e como o programa permanece em execução, realizando as ações solicitadas pelo usuário.

### Gregório Luis Brito Krol — Cadastro e consulta

Conhecer o processo de cadastro dos filmes, como eles são pesquisados e organizados, além de acompanhar o funcionamento das sessões e a disponibilidade dos assentos.

### Joao Vitor Viana — Remoção, busca e cancelamento

Estudei a verificação de vendas antes da remoção, a busca por gênero e a liberação de assentos após um cancelamento.

### Gabriel Melo Gaioso — Venda e cálculo de ingresso

Compreender como o sistema verifica a idade do cliente, permite a escolha dos assentos e aplica os descontos na compra dos ingressos.

### Arthur Veras de Lemos — Validações, bomboniere e relatório

Entender como funcionam a entrada de dados, o carrinho de compras, o controle de estoque, a aplicação do desconto nos combos e como as vendas são registradas no relatório final.

## Exemplo de uso

Exemplo ilustrativo de uma venda de meia-entrada na quinta-feira:

```text
===== COMPROVANTE =====
Venda: 1 | Código: 101 | Filme: Maré Alta no Capibaribe
Sessão: 14:00 | Assento: 10 | Tipo: meia | Valor: R$ 14.88
```

O desconto de meia-entrada é aplicado antes do desconto promocional. O exemplo acima é ilustrativo, não um registro de venda real.

## Maior dificuldade e como resolvi

Abaixo estão exemplos de dificuldades técnicas e possíveis soluções, separados por integrante. Cada integrante deve confirmar se o exemplo corresponde à sua experiência antes da entrega.

| Integrante | Possível dificuldade | Solução técnica |
|---|---|---|
| Abner Souza de Barros | Manter o menu funcionando após cada operação. | Utilizar um laço `while` e condições `if`, `elif` e `else` para encaminhar as opções. |
| Gregório Luis Brito Krol | Organizar os filmes e controlar os assentos de cada sessão. | Utilizar `sorted()` para ordenar os filmes e dicionários de conjuntos para separar os assentos por horário. |
| Joao Vitor Viana | Evitar a remoção de filmes com vendas e liberar assentos cancelados. | Verificar os registros de vendas antes da remoção e atualizar o conjunto de assentos ocupados após o cancelamento. |
| Gabriel Melo Gaioso | Validar a idade e aplicar os descontos na ordem correta. | Utilizar condições para verificar a classificação indicativa e aplicar a meia-entrada antes do desconto promocional. |
| Arthur Veras de Lemos | Controlar o estoque e identificar os produtos do combo. | Verificar as quantidades disponíveis, atualizar o estoque e identificar pipoca e refrigerante no carrinho antes de calcular o desconto. |

## Limitações

Os dados são mantidos em memória durante a execução. Ao encerrar o programa, os registros não são persistidos em arquivos ou banco de dados.

## Declaração de uso de Inteligência Artificial

- [ ] Declaro que NÃO utilizei nenhuma ferramenta de IA neste projeto.
- [x] Declaro que utilizei IA apenas para os fins permitidos no enunciado.

| Integrante | Ferramenta | Data | Pergunta feita (copie exatamente) | O que fez com a resposta |
|---|---|---|---|---|
| Abner Souza | ChatGPT Plus | 01/12 | Veja esse projeto e divida para cinco pessoas fazer esse projeto e como devemos fazer em cada parte e quais usar | Utilizei o que a IA propôs para a divisão do grupo. |
