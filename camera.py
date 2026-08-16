import cv2

print("Iniciando câmera...")

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("ERRO: não consegui abrir a câmera.")
    exit()

print("Câmera funcionando!")
print("Pressione Q para fechar.")

while True:
    sucesso, frame = camera.read()

    if not sucesso:
        print("ERRO: não consegui capturar a imagem.")
        break

    cv2.imshow("Teste da Camera", frame)

    tecla = cv2.waitKey(1) & 0xFF

    if tecla == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()