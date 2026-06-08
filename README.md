# Orion Guard — Monitoramento Ambiental de Praias

> Visão computacional aplicada à detecção de resíduos em tempo real para proteção do meio ambiente costeiro.

---

## Sobre o Projeto

O **Orion Guard** é um sistema de monitoramento ambiental que utiliza **Inteligência Artificial e Visão Computacional** para detectar resíduos (lixo) em praias em tempo real, por meio da câmera do dispositivo. O projeto combina detecção de objetos com YOLOv8, armazenamento local em SQLite e um dashboard interativo construído com Streamlit.

A proposta central é apoiar iniciativas de preservação ambiental costeira, fornecendo dados concretos sobre a presença de resíduos em pontos monitorados — de forma automatizada, acessível e contínua.

---

## Funcionalidades

- 📸 **Detecção em tempo real** de resíduos via câmera usando YOLOv8
- 🗄️ **Registro automático** em banco de dados SQLite com timestamp, local, tipo e quantidade
- 📊 **Dashboard interativo** com métricas e gráficos atualizados dinamicamente (Streamlit)
- 🖥️ **Modo standalone** via terminal (`main.py`) para execução sem interface web
- ⏱️ Lógica de **debounce de 5 segundos** para evitar registros duplicados do mesmo objeto

---

## Estrutura do Projeto

```
orion-guard/
│
├── main.py           # Execução via terminal com OpenCV puro
├── app.py            # Dashboard web interativo com Streamlit
├── database.py       # Módulo de banco de dados SQLite
├── yolov8n.pt        # Modelo pré-treinado YOLOv8 (baixado automaticamente)
└── monitoramento_praias.db  # Banco de dados gerado em tempo de execução
```

---

## Tecnologias Utilizadas

| Tecnologia | Função |
|---|---|
| [YOLOv8 (Ultralytics)](https://github.com/ultralytics/ultralytics) | Detecção de objetos em tempo real |
| [OpenCV](https://opencv.org/) | Captura e processamento de frames da câmera |
| [Streamlit](https://streamlit.io/) | Interface web e dashboard interativo |
| [SQLite3](https://docs.python.org/3/library/sqlite3.html) | Armazenamento local de registros |
| [Pandas](https://pandas.pydata.org/) | Manipulação de dados para exibição no dashboard |
| Python 3.10+ | Linguagem base do projeto |

---

## Instalação

### Pré-requisitos

- Python 3.10 ou superior
- Câmera conectada ao dispositivo (webcam ou câmera USB)
- pip atualizado

### Passo a passo

```bash
# 1. Clone o repositório
git clone https://github.com/KairoSilvestre/VisaoComputacional-IoT-GlobalSolution.git
cd orion-guard

# 2. (Opcional, mas recomendado) Crie um ambiente virtual
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows

# 3. Instale as dependências
pip install ultralytics opencv-python streamlit pandas
```

> O modelo `yolov8n.pt` será baixado automaticamente na primeira execução via Ultralytics.

---

## Como Executar

### Modo Terminal (sem interface web)

```bash
python main.py
```

A câmera será aberta diretamente. Pressione **`Q`** para encerrar o monitoramento.

### Modo Dashboard (interface Streamlit)

```bash
streamlit run app.py
```

Acesse `http://localhost:8501` no navegador. Marque o checkbox **"Ativar Monitoramento por Câmera"** para iniciar a detecção ao vivo.

---

## Banco de Dados

O arquivo `monitoramento_praias.db` é criado automaticamente na primeira execução. A tabela `registros_poluicao` armazena:

| Campo | Tipo | Descrição |
|---|---|---|
| `id` | INTEGER | Identificador único (autoincremento) |
| `timestamp` | TEXT | Data e hora da detecção |
| `local` | TEXT | Ponto de monitoramento |
| `tipo_residuo` | TEXT | Categoria do objeto detectado |
| `quantidade` | INTEGER | Número de itens detectados no frame |

---

## Classes Detectadas

O sistema atualmente identifica as seguintes categorias do modelo COCO como resíduos:

- `bottle` — garrafas
- `cup` — copos descartáveis
- `backpack` — mochilas abandonadas
- `handbag` — bolsas

> Essas classes foram mapeadas a partir do modelo pré-treinado `yolov8n.pt` (COCO dataset) como aproximação para detecção de resíduos comuns em ambientes de praia. O modelo pode ser substituído por um treinado especificamente para lixo costeiro para maior precisão.

---

## Interface

O dashboard exibe duas colunas principais:

- **Esquerda:** feed ao vivo da câmera com bounding boxes marcando os resíduos detectados
- **Direita:** métricas de alertas gerados e gráfico de barras por tipo de resíduo

---

## Melhorias Futuras

- [ ] Treinamento de modelo customizado com dataset de lixo costeiro
- [ ] Integração com mapa georreferenciado por setor de praia
- [ ] Exportação de relatórios em PDF/CSV
- [ ] Suporte a câmeras IP e feeds RTSP
- [ ] Sistema de notificações por email ou webhook

---

## Equipe

- **[Guilherme Nunes - RM558989](https://github.com/sannunez)**
- **[Kaique Zaffarani - RM556677](https://github.com/Z4ffarani)**
- **[Kairo Silvestre - RM558288](https://github.com/KairoSilvestre)**
- **[Pedro Josué - RM554913]()**