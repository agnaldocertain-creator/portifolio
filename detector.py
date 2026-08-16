from ultralytics import YOLO
import cv2
import winsound
import os
# Carrega o modelo YOLO
modelo = YOLO("yolo11n.pt")

# Abre a câmera
camera = cv2.VideoCapture(0)
arquivo_audio = "alerta.wav"
celular_detectado = False
celular_anterior = False

while True:
    # Captura uma imagem da câmera
    sucesso, frame = camera.read()

    if not sucesso:
        print("Não foi possível acessar a câmera.")
        break

    # Faz a identificação dos objetos
    resultados = modelo(frame)

    celular_detectado = False

    # Analisa os objetos encontrados
    for resultado in resultados:

        for caixa in resultado.boxes:

            classe = int(caixa.cls[0])
            nome = modelo.names[classe]

            # Verifica se o objeto é um celular
            if nome == "cell phone":
                celular_detectado = True

            # Coordenadas da caixa
            x1, y1, x2, y2 = map(int, caixa.xyxy[0])

            # Desenha a caixa
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            # Escreve o nome do objeto
            cv2.putText(
                frame,
                nome,
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 0),
                2
            )

    # Mostra o resultado na tela
    if celular_detectado:
        cv2.putText(
            frame,
            "CELULAR DETECTADO!",
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            3
        )
        if not celular_anterior:
            if os.path.exists(arquivo_audio):
                winsound.PlaySound(
                    arquivo_audio,
                    winsound.SND_FILENAME | winsound.SND_ASYNC
                )
            else:
                print("Arquivo alerta.wav não encontrado!")
        celular_anterior = True
    else:
        cv2.putText(
            frame,
            "Nenhum celular detectado",
            (30, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )
        celular_anterior = False

    # Mostra a câmera
    cv2.imshow("Detector de Celular", frame)

    # Aperte Q para sair
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# Fecha tudo
camera.release()
cv2.destroyAllWindows()
