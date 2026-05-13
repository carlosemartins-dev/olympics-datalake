"""Reprocessa o Data Lake a partir dos arquivos em raw/.
Execute na raiz do projeto: python src/build_datalake.py
"""
from pathlib import Path
import json
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

BASE = Path(__file__).resolve().parents[1]
DATA_COLETA = '2026-05-13'

def write_json(path, payload):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

raw = BASE / 'raw'
bronze = BASE / 'bronze'
gold = BASE / 'gold'
for p in [bronze, gold/'quadro_medalhas', gold/'analise_medalhas', gold/'analise_modalidades', gold/'analise_genero', BASE/'reports']:
    p.mkdir(parents=True, exist_ok=True)

hist = pd.read_csv(raw/'olympics_historico.csv')
noc = pd.read_csv(raw/'noc_regions.csv')
paris = pd.read_csv(raw/'olympics_paris2024.csv')

hist.to_parquet(bronze/'olympics_historico.parquet', index=False)
noc.to_parquet(bronze/'noc_regions.parquet', index=False)
paris.to_parquet(bronze/'olympics_paris2024.parquet', index=False)

hist_clean = hist.merge(noc, on='NOC', how='left').rename(columns={'region': 'pais_region', 'notes': 'observacao_noc'})
hist_clean['Medal'] = hist_clean['Medal'].fillna('Sem medalha')
hist_clean.to_parquet(bronze/'olympics_historico_enriquecido.parquet', index=False)

summer = hist.merge(noc, on='NOC', how='left')
summer = summer[summer['Season'].eq('Summer')].copy()
medaled = summer[summer['Medal'].notna()].copy()
medal_events = medaled.drop_duplicates(subset=['Year','Season','NOC','Sport','Event','Medal'])
hist_medals = medal_events.groupby(['Year','Season','NOC','region'], dropna=False)['Medal'].value_counts().unstack(fill_value=0).reset_index()
for col in ['Gold','Silver','Bronze']:
    if col not in hist_medals.columns:
        hist_medals[col] = 0
hist_medals = hist_medals.rename(columns={'Year':'ano','Season':'temporada','NOC':'noc','region':'pais','Gold':'ouro','Silver':'prata','Bronze':'bronze'})
hist_medals['total'] = hist_medals[['ouro','prata','bronze']].sum(axis=1)
hist_medals['fonte'] = 'olympics_historico + noc_regions'
hist_medals['tipo_registro'] = 'historico_evento_deduplicado'
hist_medals = hist_medals[['ano','temporada','noc','pais','ouro','prata','bronze','total','fonte','tipo_registro']]
paris_medals = paris[['ano','temporada','noc','pais','ouro','prata','bronze','total']].copy()
paris_medals['fonte'] = 'olympics_paris2024'
paris_medals['tipo_registro'] = 'paris2024_quadro_final'
medalhas = pd.concat([hist_medals, paris_medals], ignore_index=True)
medalhas.to_csv(bronze/'medalhas_1896_2024.csv', index=False)
medalhas.to_parquet(bronze/'medalhas_1896_2024.parquet', index=False)

modal_hist = summer.groupby(['Year','Season','Sport'], dropna=False).agg(qtd_eventos=('Event','nunique'), qtd_atletas=('ID','nunique'), qtd_nocs=('NOC','nunique')).reset_index().rename(columns={'Year':'ano','Season':'temporada','Sport':'modalidade'})
modal_hist['fonte'] = 'olympics_historico'
modal_hist['observacao'] = 'Quebra por modalidade disponível no histórico até 2016.'
paris_modal = pd.DataFrame([{'ano': 2024, 'temporada': 'Summer', 'modalidade': 'TOTAL_PARIS_2024', 'qtd_eventos': 329, 'qtd_atletas': 10500, 'qtd_nocs': 206, 'fonte': 'olympics_paris2024 / IOC summary', 'observacao': 'Registro agregado.'}])
modalidades = pd.concat([modal_hist, paris_modal], ignore_index=True)
modalidades.to_csv(bronze/'modalidades_1896_2024.csv', index=False)
modalidades.to_parquet(bronze/'modalidades_1896_2024.parquet', index=False)

atletas_sexo = summer.groupby(['Year','Season','Sex'], dropna=False).agg(qtd_atletas=('ID','nunique'), qtd_registros=('ID','size'), qtd_nocs=('NOC','nunique'), qtd_modalidades=('Sport','nunique')).reset_index().rename(columns={'Year':'ano','Season':'temporada','Sex':'sexo'})
atletas_sexo['fonte'] = 'olympics_historico'
atletas_sexo.to_csv(bronze/'atletas_por_sexo.csv', index=False)
atletas_sexo.to_parquet(bronze/'atletas_por_sexo.parquet', index=False)

quadro = paris.sort_values(['ouro','prata','bronze','total'], ascending=[False,False,False,False])
quadro.to_csv(gold/'quadro_medalhas/quadro_medalhas_2024.csv', index=False)
quadro.to_parquet(gold/'quadro_medalhas/quadro_medalhas_2024.parquet', index=False)

plt.figure(figsize=(10,6)); top10 = quadro[quadro['oficial_ioc']].head(10); plt.bar(top10['pais'], top10['total']); plt.xticks(rotation=45, ha='right'); plt.title('Top 10 países por total de medalhas - Paris 2024'); plt.ylabel('Total de medalhas'); plt.tight_layout(); plt.savefig(gold/'quadro_medalhas/quadro_medalhas_2024_plot.png', dpi=160); plt.close()

summary = medalhas.groupby(['noc','pais'], dropna=False)[['ouro','prata','bronze','total']].sum().reset_index().sort_values(['total','ouro','prata','bronze'], ascending=[False,False,False,False])
summary.to_csv(gold/'analise_medalhas/medalhas_summary.csv', index=False)
summary.to_parquet(gold/'analise_medalhas/medalhas_summary.parquet', index=False)
plt.figure(figsize=(10,6)); plot_top=summary.head(10); plt.bar(plot_top['pais'].astype(str), plot_top['total']); plt.xticks(rotation=45, ha='right'); plt.title('Top 10 países - medalhas olímpicas de verão acumuladas'); plt.ylabel('Total de medalhas'); plt.tight_layout(); plt.savefig(gold/'analise_medalhas/medalhas_plot.png', dpi=160); plt.close()

modal_top = modalidades[modalidades['ano'] < 2024].groupby('modalidade')[['qtd_eventos','qtd_atletas']].sum().reset_index().sort_values('qtd_eventos', ascending=False).head(15)
modal_top.to_csv(gold/'analise_modalidades/modalidades_top15.csv', index=False)
modal_top.to_parquet(gold/'analise_modalidades/modalidades_top15.parquet', index=False)
plt.figure(figsize=(10,6)); plt.bar(modal_top['modalidade'], modal_top['qtd_eventos']); plt.xticks(rotation=45, ha='right'); plt.title('Top 15 modalidades por quantidade de eventos históricos'); plt.ylabel('Quantidade de eventos'); plt.tight_layout(); plt.savefig(gold/'analise_modalidades/modalidades_plot.png', dpi=160); plt.close()

sexo_summary = atletas_sexo.pivot_table(index='ano', columns='sexo', values='qtd_atletas', aggfunc='sum').reset_index().fillna(0)
for s in ['F','M']:
    if s not in sexo_summary.columns: sexo_summary[s] = 0
sexo_summary['total'] = sexo_summary.get('F',0) + sexo_summary.get('M',0)
sexo_summary['participacao_feminina_pct'] = np.where(sexo_summary['total'] > 0, sexo_summary.get('F',0) / sexo_summary['total'] * 100, 0)
sexo_summary.to_csv(gold/'analise_genero/atletas_por_sexo_summary.csv', index=False)
sexo_summary.to_parquet(gold/'analise_genero/atletas_por_sexo_summary.parquet', index=False)
plt.figure(figsize=(10,6)); plt.plot(sexo_summary['ano'], sexo_summary['participacao_feminina_pct'], marker='o'); plt.title('Evolução da participação feminina nos Jogos de Verão'); plt.xlabel('Ano'); plt.ylabel('% de atletas mulheres'); plt.tight_layout(); plt.savefig(gold/'analise_genero/atletas_por_sexo_plot.png', dpi=160); plt.close()

print('Data Lake reprocessado com sucesso.')
