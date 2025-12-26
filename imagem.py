import cv2

img = cv2.imread("imagem.jpg", cv2.IMREAD_GRAYSCALE) #Imagem principal
img1 = cv2.imread('imagem.jpg', cv2.IMREAD_COLOR)
#Dados do redimensionamento para imagem a cor
escala_per = 60
largura = int(img.shape[1]*escala_per/100)
altura = int(img.shape[0]*escala_per/100)
dim = (largura, altura)

#Dados do redimensionamento para imagem cinza
escala_per1 = 60
largura1 = int(img.shape[1]*escala_per/100)
altura1 = int(img.shape[0]*escala_per/100)
dim1 = (largura, altura)

img2 = cv2.resize(img, dim, interpolation=cv2.INTER_AREA) #Imagem redimensionada 
cv2.imshow("Imagem", img2)

img3 = cv2.resize(img1, dim1, interpolation=cv2.INTER_AREA) #Imagem redimensionada 
cv2.imshow("Imagem1", img3) 


cv2.waitKey(0)
cv2.destroyAllWindows()