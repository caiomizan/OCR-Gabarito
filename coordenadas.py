import cv2

def find_coordinates_resized(img_path, scale_percent=100):
    """
    Ferramenta interativa com imagem redimensionada
    scale_percent: porcentagem do tamanho original (50 = metade do tamanho)
    """
    # Carregar imagem original
    img_original = cv2.imread(img_path)
    
    if img_original is None:
        print("Erro ao carregar imagem")
        return
    
    # Calcular novas dimensões
    width = int(img_original.shape[1] * scale_percent / 100)
    height = int(img_original.shape[0] * scale_percent / 100)
    dim = (width, height)
    
    # Redimensionar
    img_resized = cv2.resize(img_original, dim, interpolation=cv2.INTER_AREA)
    clone = img_resized.copy()
    
    # Fator de escala para converter coordenadas
    scale_factor = 100 / scale_percent
    
    def click_event(event, x, y, flags, params):
        if event == cv2.EVENT_LBUTTONDOWN:
            # Desenhar círculo na imagem redimensionada
            cv2.circle(clone, (x, y), 3, (0, 255, 0), -1)
            
            # Converter para coordenadas originais
            x_orig = int(x * scale_factor)
            y_orig = int(y * scale_factor)
            
            print(f"\nCoordenadas na imagem REDIMENSIONADA: ({x}, {y})")
            print(f"Coordenadas na imagem ORIGINAL: ({x_orig}, {y_orig})")
            print(f"Para usar no template: 'A': ({x_orig-12}, {y_orig-12}, 25, 25)")
            print("-" * 50)
            
            cv2.imshow("Imagem Redimensionada", clone)
    
    cv2.imshow("Imagem Redimensionada", clone)
    cv2.setMouseCallback("Imagem Redimensionada", click_event)
    
    print(f"Imagem redimensionada para {scale_percent}% do tamanho original")
    print("Clique nos bubbles para obter as coordenadas")
    print("Pressione ESC para sair")
    
    while True:
        key = cv2.waitKey(1) & 0xFF
        if key == 27:  # ESC
            break
    
    cv2.destroyAllWindows()

# Usar com 50% do tamanho original
find_coordinates_resized('imagem_retificada.jpg', scale_percent=100)