import cv2
import matplotlib.pyplot as plt
image = cv2.imread('example (1) (1).jpg')
height, width = image.shape[:2]
start_point = (50, height // 2)
end_point = (width - 50, height // 2)
cv2.arrowedLine(
    image,
    start_point,
    end_point,
    (0, 255, 0),
    3,
    tipLength=0.03
)
cv2.arrowedLine(
    image,
    end_point,
    start_point,
    (0, 255, 0),
    3,
    tipLength=0.03
)
text = f'Width: {width} px'
text_position = (width // 3, (height // 2) - 20)
cv2.putText(
    image,
    text,
    text_position,
    cv2.FONT_HERSHEY_SIMPLEX,
    1,
    (255, 0, 0),
    2
)
cv2.imwrite('output/annotated_image.jpg', image)
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
plt.figure(figsize=(12, 6))
plt.imshow(image_rgb)
plt.title('Annotated Image Width')
plt.axis('off')
plt.show()
