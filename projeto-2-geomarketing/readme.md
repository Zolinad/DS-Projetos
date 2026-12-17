# Inteligência de Varejo: Geomarketing na Região Metropolitana de Belém e Ananindeua

## Sobre o Projeto

Projeto focado em análise geoespacial e densidade de consumo na Grande Belém (RMB). O sistema cruza dados demográficos sintéticos (população e renda média) com a localização de lojas físicas para apoiar decisões de expansão e inteligência de mercado.

## Funcionalidades

- **Mapa Analítico Interativo:** Visualização espacial utilizando Plotly Express (`scatter_map` / MapLibre) com escala de cores por renda média e tamanho proporcional à população, sem necessidade de chave de API.
- **Sobreposição de Lojas Físicas:** Camada adicional no mapa destacando a localização das unidades operacionais existentes (`add_scattermap`).
- **Filtros Dinâmicos por Zona:** Seleção de bairros/regiões específicas na barra lateral.
- **KPIs de Mercado:** População total da área filtrada, renda média e contagem de lojas na região.
- **Base de Dados:** Aba dedicada para inspeção das tabelas demográficas e operacionais brutas.

## Lógica e Aplicabilidade (Transfer Learning)

A análise combina dispersão geográfica com potencial de consumo para identificar áreas subatendidas ou canibalização de lojas. Aplicável em:

1. **Expansão de Franquias:** Escolha de novos pontos comerciais com base em renda e densidade populacional.
2. **Logística de Última Milha:** Planejamento de centros de distribuição próximos aos clusters de maior demanda.
3. **Marketing Regional:** Direcionamento de campanhas para zonas com maior poder aquisitivo.

## Stack Técnico

- **Streamlit:** Dashboard e filtros interativos.
- **Pandas / NumPy:** Geração e manipulação de dados geoespaciais sintéticos.
- **Plotly Express (MapLibre + Carto Positron):** Renderização de mapas interativos.
