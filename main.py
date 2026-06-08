import cv2
from ultralytics import YOLO
import datetime


model = YOLO("yolov8n.pt") 

cap = cv2.VideoCapture(0)

print("Iniciando monitoramento da praia em tempo real... Pressione 'q' para sair.")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("Falha ao capturar frame da câmera.")
        break

    results = model(frame, conf=0.5, verbose=False)

    total_lixo_detectado = 0

    for result in results:
        boxes = result.boxes
        for box in boxes:
            cls = int(box.cls[0])
            label = model.names[cls]
            
            if label in ['bottle', 'cup', 'backpack', 'handbag']: 
                total_lixo_detectado += 1
                
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)
                cv2.putText(frame, f"Alerta: {label}", (x1, y1 - 10), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

    if total_lixo_detectado > 0:
        log_evento = {
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "local": "Praia Central - Setor Norte",
            "quantidade_residuos": total_lixo_detectado
        }
     
    cv2.putText(frame, f"Residuos na Orla: {total_lixo_detectado}", (20, 50), 
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Monitoramento Ambiental - Global Solution", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()