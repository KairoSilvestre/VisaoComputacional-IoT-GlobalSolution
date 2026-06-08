import streamlit as st
import cv2
from ultralytics import YOLO
import pandas as pd
import database as db
import time

st.set_page_config(page_title="Orion Guard - Monitoramento", layout="wide")
st.title("🌊 Orion Guard - Monitoramento Ambiental de Praias")
st.subheader("Visão Computacional aplicada à detecção de resíduos em tempo real")

@st.cache_resource
def carregar_modelo():
    return YOLO("yolov8n.pt")

model = carregar_modelo()

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### Câmera ao Vivo")
    run_analise = st.checkbox("Ativar Monitoramento por Câmera", value=False)
    st_frame = st.empty() 

with col2:
    st.markdown("### Dados Acumulados")
    metrica_placeholder = st.empty()
    grafico_placeholder = st.empty()


if run_analise:
    cap = cv2.VideoCapture(0)
    ultimo_envio_bd = 0 

    while cap.isOpened() and run_analise:
        success, frame = cap.read()
        if not success:
            st.error("Erro ao acessar a câmera.")
            break

        results = model(frame, conf=0.5, verbose=False)
        total_lixo = 0
        tipo_lixo_encontrado = "Nenhum"

        for result in results:
            for box in result.boxes:
                cls = int(box.cls[0])
                label = model.names[cls]
                
                if label in ['bottle', 'cup', 'backpack', 'handbag']:
                    total_lixo += 1
                    tipo_lixo_encontrado = label
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (255, 0, 0), 2)
                    cv2.putText(frame, f"Lixo: {label}", (x1, y1 - 10), 
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 2)

        if total_lixo > 0 and (time.time() - ultimo_envio_bd > 5):
            db.salvar_detectado("Praia Central - Posto 1", tipo_lixo_encontrado, total_lixo)
            ultimo_envio_bd = time.time()

        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        st_frame.image(frame_rgb, channels="RGB", use_container_width=True)
 
        historico = db.obter_historico()
        if historico:
            df = pd.DataFrame(historico, columns=["Horário", "Local", "Tipo", "Quantidade"])
            
            metrica_placeholder.metric("Total de Alertas Gerados", len(df))
            
            grafico_dados = df.groupby("Tipo")["Quantidade"].sum().reset_index()
            grafico_placeholder.bar_chart(data=grafico_dados, x="Tipo", y="Quantidade")

    cap.release()
else:
    st.write("Marque o checkbox acima para iniciar a câmera.")
    
    historico = db.obter_historico()
    if historico:
        df = pd.DataFrame(historico, columns=["Horário", "Local", "Tipo", "Quantidade"])
        with col2:
            st.metric("Total de Alertas Gerados", len(df))
            st.dataframe(df, use_container_width=True)