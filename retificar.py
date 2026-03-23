import cv2
import numpy as np
import utlis

# Configurações de proporção
widthImg, heightImg = 700, 700

def retificar_imagem(path_imagem):
    # 1. Carregar e redimensionar
    img = cv2.imread(path_imagem)
    img = cv2.resize(img, (widthImg, heightImg))
    
    # 2. Pré-processamento para encontrar contornos
    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    imgBlur = cv2.GaussianBlur(imgGray, (5, 5), 1)
    imgCanny = cv2.Canny(imgBlur, 10, 50)

    # 3. Localizar o contorno principal (Área das questões)
    contours, _ = cv2.findContours(imgCanny, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    rectCon = utlis.rectContour(contours)

    if len(rectCon) > 0:
        # Encontrar os pontos dos cantos e reordenar
        biggestPoints = utlis.getCornerPoints(rectCon[0])
        biggestPoints = utlis.reorder(biggestPoints)
        
        # Aplicar correção de perspectiva
        pts1 = np.float32(biggestPoints)
        pts2 = np.float32([[0, 0], [widthImg, 0], [0, heightImg], [widthImg, heightImg]])
        matrix = cv2.getPerspectiveTransform(pts1, pts2)
        imgWarp = cv2.warpPerspective(img, matrix, (widthImg, heightImg))
        
        print("✅ Imagem retificada com sucesso!")
    else:
        # Fallback caso não encontre contorno
        imgWarp = img
        print("⚠️ Contorno não encontrado, usando imagem redimensionada original.")

    return imgWarp

# --- EXEMPLO DE USO ---
# Caminho da imagem de entrada
imagem_entrada = "quadro_alternativas.jpg"

# Retificar a imagem
imagem_retificada = retificar_imagem(imagem_entrada)

# Salvar a imagem retificada
nome_saida = "imagem_retificada.jpg"
cv2.imwrite(nome_saida, imagem_retificada)
print(f"💾 Imagem retificada salva como '{nome_saida}'")

# Mostrar resultado (opcional)
#cv2.imshow("Imagem Original", cv2.imread(imagem_entrada))
#cv2.imshow("Imagem Retificada", imagem_retificada)
print("🖼️ Pressione qualquer tecla para fechar as janelas...")
cv2.waitKey(0)
cv2.destroyAllWindows()