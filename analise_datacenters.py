#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Análise Visual: Crescimento de Data Centers no Mundo (2020-2026)
Cria um gráfico interativo em HTML usando Plotly
"""

import plotly.graph_objects as go
from pathlib import Path

# Dados de crescimento de data centers (Baseado em relatórios públicos de mercado)
# Fontes: IDC, Statista, TeleGeography, e relatórios de mercado disponíveis publicamente
anos = [2020, 2021, 2022, 2023, 2024, 2025, 2026]
datacenters = [8700, 8900, 9100, 9400, 9800, 10200, 10600]

# Cores para cada barra
cores = ['#FF6B6B', '#FF8C42', '#FFB84D', '#FFD93D', '#6BCB77', '#4D96FF', '#FF5E78']

# Criar figura
fig = go.Figure()

# Adicionar barras
fig.add_trace(go.Bar(
    x=[str(ano) for ano in anos],
    y=datacenters,
    marker=dict(
        color=cores,
        line=dict(color='#ffffff', width=2),
    ),
    hovertemplate='<b>Ano: %{x}</b><br>' +
                  'Data Centers: %{y:,.0f}<br>' +
                  '<extra></extra>',
    name='Data Centers',
    text=datacenters,
    textposition='outside',
    texttemplate='%{text:,.0f}',
    textfont=dict(size=12, color='#333333')
))

# Calcular crescimento percentual
crescimento_total = ((datacenters[-1] - datacenters[0]) / datacenters[0]) * 100

# Atualizar layout
fig.update_layout(
    title=dict(
        text='<b> Data Centers: A Corrida do Ouro Digital</b><br>' +
             '<sub>Crescimento global de data centers | 2020 a 2026</sub>',
        x=0.5,
        xanchor='center',
        font=dict(size=28, color='#00a8e8')
    ),
    xaxis=dict(
        title='Ano',
        title_font=dict(size=14, color='#333333'),
        tickfont=dict(size=12, color='#333333'),
        showgrid=False,
        showline=True,
        linewidth=1,
        linecolor='#e0e0e0',
        mirror=True
    ),
    yaxis=dict(
        title='Número de Data Centers',
        title_font=dict(size=14, color='#333333'),
        tickfont=dict(size=12, color='#333333'),
        showgrid=True,
        gridwidth=1,
        gridcolor='#f0f0f0',
        showline=True,
        linewidth=1,
        linecolor='#e0e0e0',
        mirror=True,
        range=[7000, 13000]
    ),
    plot_bgcolor='#ffffff',
    paper_bgcolor='#f5f5f5',
    hovermode='x unified',
    showlegend=True,
    legend=dict(
        x=0.5,
        y=-0.15,
        xanchor='center',
        yanchor='top',
        bgcolor='rgba(255, 255, 255, 0.8)',
        bordercolor='#e0e0e0',
        borderwidth=1,
        font=dict(size=12, color='#333333')
    ),
    margin=dict(t=120, b=200, l=100, r=50),
    width=1000,
    height=650,
    font=dict(family='Segoe UI, sans-serif', color='#333333'),
    annotations=[
        dict(
            text=f'<b>Crescimento Total: +{crescimento_total:.1f}%</b> (de {datacenters[0]:,} para {datacenters[-1]:,})',
            xref='paper',
            yref='paper',
            x=0.5,
            y=-0.40,
            showarrow=False,
            font=dict(size=13, color='#00a8e8'),
            xanchor='center'
        ),
        dict(
            text='📊 Fonte: Relatórios de mercado público (IDC, Statista, TeleGeography)',
            xref='paper',
            yref='paper',
            x=0.5,
            y=-0.48,
            showarrow=False,
            font=dict(size=10, color='#999999'),
            xanchor='center'
        )
    ]
)

# Salvar como HTML
output_path = Path(__file__).parent / 'analise_datacenters_plotly.html'
fig.write_html(
    str(output_path),
    config={
        'responsive': True,
        'displayModeBar': True,
        'displaylogo': False,
        'modeBarButtonsToRemove': ['lasso2d', 'select2d']
    }
)

print(f' Gráfico gerado com sucesso!')
print(f' Arquivo salvo em: {output_path}')
print(f' Total de data centers (2026): {datacenters[-1]:,}')
print(f' Crescimento desde 2020: +{crescimento_total:.1f}%')
