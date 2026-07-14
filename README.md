# 📊 AI Business Intelligence Platform

Plataforma de Business Intelligence com Python e Streamlit, unindo **análise de dados,
Machine Learning e um assistente de IA** para transformar dados de vendas em insights
de negócio — pronta para rodar localmente e para publicar no seu portfólio.

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![License](https://img.shields.io/badge/license-MIT-green)

---

## ✨ Funcionalidades

- 📈 **Visão Executiva** com KPIs (receita, lucro estimado, ticket médio, satisfação)
- 📊 **Vendas** — evolução diária/mensal e sazonalidade
- 🛒 **Produtos** — ranking, curva ABC e satisfação por categoria
- 👥 **Clientes** — perfil demográfico, formas de pagamento, top clientes
- 🌎 **Regiões** — receita por estado, treemap por região
- 🤖 **Machine Learning** — previsão de receita futura (Random Forest / Regressão Linear)
- 💬 **Assistente de IA** — perguntas em linguagem natural sobre os dados (modo local
  gratuito, com opção de plugar um LLM)
- 📄 **Relatórios** — exportação em CSV e Excel

---

## 🗂️ Estrutura do projeto

```
AI-Business-Intelligence-Platform/
├── app.py                       # Página inicial (Visão Executiva)
├── requirements.txt
├── .streamlit/
│   ├── config.toml              # Tema escuro do dashboard
│   └── secrets.toml.example     # Modelo para chave de LLM (opcional)
├── datasets/
│   ├── gerar_dataset.py         # Gera o CSV de exemplo
│   └── vendas_ecommerce.csv     # Dataset já gerado (3.000 vendas)
├── pages/
│   ├── 1_📈_Vendas.py
│   ├── 2_🛒_Produtos.py
│   ├── 3_👥_Clientes.py
│   ├── 4_🌎_Regioes.py
│   ├── 5_📈_Machine_Learning.py
│   ├── 6_🤖_Assistente_IA.py
│   └── 7_📄_Relatorios.py
├── machine_learning/
│   └── previsao.py               # Treino e previsão de receita
├── ai/
│   └── chatbot.py                 # Lógica do assistente (local + LLM opcional)
└── utils/
    ├── helpers.py                 # Carregamento de dados, filtros, KPIs
    └── charts.py                  # Gráficos Plotly reutilizáveis
```

---

## 🚀 Como rodar localmente

### 1. Clone / extraia o projeto e entre na pasta
```bash
cd AI-Business-Intelligence-Platform
```

### 2. Crie e ative um ambiente virtual

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux/Mac:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Instale as dependências
```bash
pip install -r requirements.txt
```

### 4. (Opcional) Gere um novo dataset
O projeto já vem com `datasets/vendas_ecommerce.csv` pronto (3.000 registros).
Se quiser gerar um novo dataset sintético:
```bash
python datasets/gerar_dataset.py
```

### 5. Execute o dashboard
```bash
streamlit run app.py
```

O navegador abrirá automaticamente em `http://localhost:8501`.

---

## 🤖 Ativando o modo LLM no Assistente de IA (opcional)

Por padrão, o Assistente de IA responde perguntas comuns analisando o dataframe
diretamente (sem custo, sem chave de API). Para habilitar respostas totalmente livres
com um modelo de linguagem:

1. Instale o pacote opcional:
   ```bash
   pip install openai
   ```
2. Copie `.streamlit/secrets.toml.example` para `.streamlit/secrets.toml`
3. Preencha com sua chave:
   ```toml
   OPENAI_API_KEY = "sua-chave-aqui"
   ```

O arquivo `secrets.toml` já está no `.gitignore` e nunca deve ser commitado.

---

## 🧠 Sobre o dataset

O arquivo `vendas_ecommerce.csv` é sintético (gerado por script), com colunas:

| Coluna | Descrição |
|---|---|
| `ID_Venda` | Identificador único do pedido |
| `Data_Venda` | Data da venda |
| `Cliente`, `Idade_Cliente`, `Genero` | Dados do cliente |
| `Regiao`, `Estado`, `Cidade` | Localização da venda |
| `Categoria`, `Produto` | Item vendido |
| `Quantidade`, `Preco_Unitario`, `Valor_Total` | Valores da venda |
| `Canal_Venda`, `Forma_Pagamento` | Canal e pagamento |
| `Satisfacao_Cliente` | Nota de 1 a 5 |
| `Frete`, `Dias_Entrega` | Logística |

Você pode substituir por dados reais desde que mantenha essas colunas
(ou ajuste `utils/helpers.py` e `utils/charts.py` de acordo).

---

## 🛠️ Tecnologias

Python · Streamlit · Pandas · NumPy · Plotly · Scikit-Learn (Random Forest,
Regressão Linear) · OpenPyXL · (opcional) OpenAI

---

## 🎯 Objetivo

Projeto de portfólio para demonstrar habilidades em Análise de Dados, Business
Intelligence, Machine Learning e integração com IA — alinhado a vagas de
Analista de Dados/BI, Cientista de Dados e Engenheiro de IA.

## 👨‍💻 Autor

**Cleison Lima** — Professor de TI | Desenvolvimento de Sistemas | Ciência de Dados | IA
