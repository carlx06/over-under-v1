# Over/Under V1 Scaffold

Estrutura inicial de um sistema de análise Over/Under com arquitetura modular.

## O que já vem pronto
- Web app em Streamlit
- Motor simples de análise de gols esperados
- Probabilidades de Over/Under usando Poisson
- Motor de decisão com edge vs. odd da casa
- Dados simulados para rodar sem API
- Salvamento de previsões em CSV

## Como rodar

### 1) Criar ambiente virtual (Windows)
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 2) Rodar o app
Na raiz do projeto:
```bash
streamlit run app/main.py
```

## Estrutura
- `app/`: interface Streamlit
- `core/`: lógica de análise e decisão
- `data/`: dados simulados / conectores futuros de API
- `storage/`: persistência em CSV
- `config/`: parâmetros do sistema
- `tests/`: testes básicos

## Próximos passos
1. Substituir dados simulados por API real
2. Adicionar ligas reais e filtro por data
3. Salvar resultados finais dos jogos
4. Medir ROI, hit rate e CLV
5. Evoluir para app público/privado
