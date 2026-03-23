import cv2
import numpy as np

def extrair_quadro_alternativas(caminho_imagem):
    img = cv2.imread(caminho_imagem)
    if img is None:
        print("Erro ao carregar a imagem.")
        return
        
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # Blur leve para reduzir ruído
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    
    # Canny para bordas
    edged = cv2.Canny(blur, 50, 150)
    
    # Dilatação para conectar bordas quebradas
    kernel = np.ones((5,5), np.uint8)
    dilated = cv2.dilate(edged, kernel, iterations=2)
    
    # Buscamos contornos com hierarquia (RETR_TREE)
    contornos, hierarquia = cv2.findContours(dilated, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    if not contornos:
        print("Nenhum contorno encontrado.")
        return

    # Vamos analisar a hierarquia para encontrar o retângulo das alternativas
    altura_imagem, largura_imagem = img.shape[:2]
    area_total = altura_imagem * largura_imagem
    
    candidatos = []
    
    for i, c in enumerate(contornos):
        peri = cv2.arcLength(c, True)
        approx = cv2.approxPolyDP(c, 0.02 * peri, True)
        
        # Verifica se é um retângulo (4 pontos)
        if len(approx) == 4:
            area = cv2.contourArea(c)
            x, y, w, h = cv2.boundingRect(c)
            
            # Calcula a proporção do retângulo
            proporcao = w / h if h > 0 else 0
            
            # Critérios para identificar o retângulo das alternativas:
            # 1. Área entre 10% e 60% da imagem total (nem muito pequeno, nem muito grande)
            # 2. Proporção próxima de um retângulo típico de alternativas (entre 0.8 e 1.5)
            # 3. Deve estar centralizado verticalmente (y entre 20% e 80% da altura)
            # 4. Deve ocupar boa parte da largura (w entre 50% e 95% da largura)
            
            area_percentual = (area / area_total) * 100
            posicao_y_percentual = (y / altura_imagem) * 100
            largura_percentual = (w / largura_imagem) * 100
            
            if (10 < area_percentual < 60 and 
                0.7 < proporcao < 2.0 and
                20 < posicao_y_percentual < 80 and
                50 < largura_percentual < 95):
                
                # Verifica a hierarquia: deve ser um contorno filho (ter pai)
                # Isso ajuda a identificar que está dentro de outro contorno (a folha)
                if hierarquia[0][i][3] != -1:
                    candidatos.append((c, area, y, x, w, h))
    
    # Se não encontrou candidatos com hierarquia, tenta uma abordagem mais simples
    if not candidatos:
        print("Não encontrou candidatos com hierarquia, tentando método alternativo...")
        for i, c in enumerate(contornos):
            peri = cv2.arcLength(c, True)
            approx = cv2.approxPolyDP(c, 0.02 * peri, True)
            
            if len(approx) == 4:
                area = cv2.contourArea(c)
                x, y, w, h = cv2.boundingRect(c)
                
                # Critérios mais simples baseados na posição e tamanho
                if (y > altura_imagem * 0.2 and 
                    y + h < altura_imagem * 0.8 and
                    w > largura_imagem * 0.5 and
                    w < largura_imagem * 0.95 and
                    area > area_total * 0.15):
                    candidatos.append((c, area, y, x, w, h))
    
    # Ordena candidatos pela posição vertical (mais provável que o quadro de alternativas esteja centralizado)
    if candidatos:
        # Primeiro tenta pegar o que está mais centralizado verticalmente
        candidatos.sort(key=lambda x: abs(x[2] - altura_imagem/2))
        
        # Pega o melhor candidato
        melhor_candidato = candidatos[0][0]
        x, y, w, h = cv2.boundingRect(melhor_candidato)
        
        # Adiciona uma pequena margem de segurança
        margem = int(min(w, h) * 0.02)  # 2% de margem
        x = max(0, x - margem)
        y = max(0, y - margem)
        w = min(img.shape[1] - x, w + 2*margem)
        h = min(img.shape[0] - y, h + 2*margem)
        
        # Recorte
        recorte = img[y:y+h, x:x+w]
        
        cv2.imwrite('quadro_alternativas.jpg', recorte)
        print(f"Sucesso! Quadro de alternativas salvo. Dimensões: {w}x{h}")
        
        # Opcional: desenhar o retângulo encontrado para debug
        img_debug = img.copy()
        cv2.rectangle(img_debug, (x, y), (x+w, y+h), (0, 255, 0), 3)
        cv2.imwrite('debug_quadro.jpg', img_debug)
        
    else:
        print("Não foi possível encontrar o quadro de alternativas.")

# Teste com diferentes imagens
extrair_quadro_alternativas('imgs/gab20q02.jpg')