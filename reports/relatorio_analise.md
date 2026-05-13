# Relatório de Análise - Data Lake Olímpico

## 1. Quadro de medalhas Paris 2024

O dataset `gold/quadro_medalhas/quadro_medalhas_2024.csv` contém o quadro final de medalhas por NOC/país.

- País líder por total de medalhas: **United States**, com **126** medalhas.
- Brasil em Paris 2024: **3** ouro, **7** prata, **10** bronze, **20** no total.

## 2. Medalhas históricas integradas

A tabela `bronze/medalhas_1896_2024.csv` junta o histórico olímpico de verão até 2016 com o quadro agregado de Paris 2024.

Top 5 acumulado por total de medalhas no projeto:

| Posição | País | NOC | Total | Ouro | Prata | Bronze |
|---:|---|---|---:|---:|---:|---:|
| 1 | USA | USA | 2544 | 1035 | 802 | 707 |
| 2 | Russia | URS | 1005 | 394 | 317 | 294 |
| 3 | UK | GBR | 892 | 278 | 316 | 298 |
| 4 | France | FRA | 834 | 249 | 281 | 304 |
| 5 | Germany | GER | 809 | 245 | 274 | 290 |

## 3. Modalidades

A análise de modalidades usa a base histórica com quebra por esporte até 2016. Paris 2024 foi registrado apenas como linha agregada porque o CSV raw utilizado para 2024 é um quadro de medalhas, não uma base por evento.

## 4. Gênero

A análise `gold/analise_genero` calcula a evolução da participação feminina no histórico olímpico de verão.

## 5. Observação importante sobre nomes de arquivos

O enunciado cita `1986_2024`, mas os Jogos Olímpicos modernos começaram em 1896. Por isso, o projeto usa `1896_2024` como nome principal e mantém cópias/aliases com `1986_2024` para compatibilidade com o enunciado.
