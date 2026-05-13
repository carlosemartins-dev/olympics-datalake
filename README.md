# Olympics Data Lake

Projeto de Data Lake local para análise dos Jogos Olímpicos, organizado em camadas **raw**, **bronze** e **gold**.

> Data de geração/coleta do projeto: 2026-05-13

## Objetivo

Criar uma estrutura versionável em Git/GitHub contendo dados brutos, metadados JSON, conversões para Parquet, integrações via JOIN e datasets finais para análise do quadro de medalhas.

## Estrutura do projeto

```text
olympics-datalake/
├── README.md
├── metadata_schema.json
├── requirements.txt
├── raw/
├── bronze/
├── gold/
│   ├── quadro_medalhas/
│   ├── analise_medalhas/
│   ├── analise_modalidades/
│   └── analise_genero/
├── notebooks/
├── src/
└── reports/
```

## Camadas do Data Lake

### raw/
Contém os arquivos brutos em CSV e metadados JSON:

- `olympics_historico.csv`: registros históricos por atleta-evento.
- `noc_regions.csv`: tabela auxiliar de códigos NOC e países/regiões.
- `olympics_paris2024.csv`: quadro final de medalhas de Paris 2024.

### bronze/
Contém conversões Parquet dos arquivos brutos e datasets integrados:

- `olympics_historico.parquet`
- `noc_regions.parquet`
- `olympics_paris2024.parquet`
- `olympics_historico_enriquecido.parquet`: resultado do JOIN entre histórico e NOC.
- `medalhas_1896_2024.parquet/.csv`: medalhas por país/ano, integrando histórico e Paris 2024.
- `modalidades_1896_2024.parquet/.csv`: resumo de modalidades por ano.
- `atletas_por_sexo.parquet/.csv`: resumo de atletas por sexo no histórico.

### gold/
Contém datasets prontos para análise, visualizações e notebooks:

- `quadro_medalhas/quadro_medalhas_2024.csv`
- `analise_medalhas/medalhas_summary.csv`
- `analise_modalidades/modalidades_top15.csv`
- `analise_genero/atletas_por_sexo_summary.csv`
- gráficos `.png` e notebooks `.ipynb`.

## Fontes dos dados

1. **120 years of Olympic history: athletes and results** — dataset histórico com `athlete_events.csv` e `noc_regions.csv`.
2. **2024 Summer Olympics medal table** — quadro final de medalhas de Paris 2024.

## Observação sobre 1986 x 1896

O enunciado usa nomes como `medalhas_1986_2024`, mas os Jogos Olímpicos modernos começaram em **1896**. O projeto usa `1896_2024` como nome principal e mantém arquivos alias com `1986_2024` para facilitar a conferência do professor.

## Como executar

1. Instale as dependências:

```bash
pip install -r requirements.txt
```

2. Execute o notebook principal:

```bash
jupyter notebook notebooks/processamento_datalake.ipynb
```

3. Ou execute o script de processamento:

```bash
python src/build_datalake.py
```

## Como versionar no GitHub

```bash
git init
git add .
git commit -m "Projeto Data Lake Olimpíadas"
git branch -M main
git remote add origin https://github.com/SEU_USUARIO/olympics-datalake.git
git push -u origin main
```

Depois, compartilhe o link do repositório no Google Classroom.

## Principais entregáveis

- Estrutura de pastas do Data Lake.
- Metadados JSON na camada raw, bronze e gold.
- Arquivos Parquet na camada bronze.
- Datasets finais e gráficos na camada gold.
- Notebooks Jupyter e relatório em Markdown.
