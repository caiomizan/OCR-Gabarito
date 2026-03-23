import cv2

import numpy as np



# Define the function to detect filled bubbles

def detect_bubbles(img_path, bubble_positions, threshold=150):

    # Load the image in grayscale and color

    img_gray = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

    img_color = cv2.imread(img_path)  # Load color image for drawing



    # Preprocess the image (blurring helps reduce noise)

    blurred_img = cv2.GaussianBlur(img_gray, (5, 5), 0)



    # Threshold the image to create a binary image

    _, binary_img = cv2.threshold(blurred_img, threshold, 255, cv2.THRESH_BINARY_INV)



    results = {}

   

    # Create a copy of the color image to draw on

    img_with_circles = img_color.copy()

   

    # Loop over each bubble position

    for question, positions in bubble_positions.items():

        selected_option = None

        max_non_white_pixels = 0



        # Check each bubble option for the current question

        for option, pos in positions.items():

            x, y, w, h = pos

            bubble_roi = binary_img[y:y+h, x:x+w]



            # Count the number of non-white pixels in the bubble region

            non_white_pixels = cv2.countNonZero(bubble_roi)



            # Draw rectangle around each bubble

            cv2.rectangle(img_with_circles, (x, y), (x + w, y + h), (0, 255, 0), 2)

           

            # Add option label near the bubble

            cv2.putText(img_with_circles, option, (x + 10, y - 10),

                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)



            # If this option has more filled pixels, it's considered filled

            if non_white_pixels > max_non_white_pixels:

                max_non_white_pixels = non_white_pixels

                selected_option = option



        # Draw the selected option in a different color (red)

        if selected_option:

            x, y, w, h = positions[selected_option]

            cv2.rectangle(img_with_circles, (x, y), (x + w, y + h), (0, 0, 255), 3)

           

        # Record the selected option for each question

        results[question] = selected_option



    return results, img_with_circles



# Define the positions of bubbles in (x, y, width, height) format

bubble_positions_20 = {

    1: {'A': (216, 68, 35, 35), 'B': (255, 68, 35, 35), 'C': (294, 68, 35, 35), 'D': (333, 68, 35, 35), 'E': (372, 68, 35, 35)},

    2: {'A': (216, 126, 35, 35), 'B': (255, 126, 35, 35), 'C': (294, 126, 35, 35), 'D': (333, 126, 35, 35), 'E': (372, 126, 35, 35)},

    3: {'A': (216, 185, 35, 35), 'B': (255, 185, 35, 35), 'C': (294, 185, 35, 35), 'D': (333, 185, 35, 35), 'E': (372, 185, 35, 35)},

    4: {'A': (216, 243, 35, 35), 'B': (255, 243, 35, 35), 'C': (294, 243, 35, 35), 'D': (333, 243, 35, 35), 'E': (372, 243, 35, 35)},

    5: {'A': (216, 302, 35, 35), 'B': (255, 302, 35, 35), 'C': (294, 302, 35, 35), 'D': (333, 302, 35, 35), 'E': (372, 302, 35, 35)},

    6: {'A': (216, 360, 35, 35), 'B': (255, 360, 35, 35), 'C': (294, 360, 35, 35), 'D': (333, 360, 35, 35), 'E': (372, 360, 35, 35)},

    7: {'A': (216, 420, 35, 35), 'B': (255, 420, 35, 35), 'C': (294, 420, 35, 35), 'D': (333, 420, 35, 35), 'E': (372, 420, 35, 35)},

    8: {'A': (216, 479, 35, 35), 'B': (255, 479, 35, 35), 'C': (294, 479, 35, 35), 'D': (333, 479, 35, 35), 'E': (372, 479, 35, 35)},

    9: {'A': (216, 537, 35, 35), 'B': (255, 537, 35, 35), 'C': (294, 537, 35, 35), 'D': (333, 537, 35, 35), 'E': (372, 537, 35, 35)},

    10:{'A': (216, 598, 35, 35), 'B': (255, 598, 35, 35), 'C': (294, 598, 35, 35), 'D': (333, 598, 35, 35), 'E': (372, 598, 35, 35)},



    11:{'A': (468, 68, 35, 35), 'B': (507, 68, 35, 35), 'C': (546, 68, 35, 35), 'D': (585, 68, 35, 35), 'E': (624, 68, 35, 35)},

    12:{'A': (468, 126, 35, 35), 'B': (507, 126, 35, 35), 'C': (546, 126, 35, 35), 'D': (585, 126, 35, 35), 'E': (624, 126, 35, 35)},

    13:{'A': (468, 185, 35, 35), 'B': (507, 185, 35, 35), 'C': (546, 185, 35, 35), 'D': (585, 185, 35, 35), 'E': (624, 185, 35, 35)},

    14:{'A': (468, 243, 35, 35), 'B': (507, 243, 35, 35), 'C': (546, 243, 35, 35), 'D': (585, 243, 35, 35), 'E': (624, 243, 35, 35)},

    15:{'A': (468, 302, 35, 35), 'B': (507, 302, 35, 35), 'C': (546, 302, 35, 35), 'D': (585, 302, 35, 35), 'E': (624, 302, 35, 35)},

    16:{'A': (468, 360, 35, 35), 'B': (507, 360, 35, 35), 'C': (546, 360, 35, 35), 'D': (585, 360, 35, 35), 'E': (624, 360, 35, 35)},

    17:{'A': (468, 420, 35, 35), 'B': (507, 420, 35, 35), 'C': (546, 420, 35, 35), 'D': (585, 420, 35, 35), 'E': (624, 420, 35, 35)},

    18:{'A': (468, 479, 35, 35), 'B': (507, 479, 35, 35), 'C': (546, 479, 35, 35), 'D': (585, 479, 35, 35), 'E': (624, 479, 35, 35)},

    19:{'A': (468, 537, 35, 35), 'B': (507, 537, 35, 35), 'C': (546, 537, 35, 35), 'D': (585, 537, 35, 35), 'E': (624, 537, 35, 35)},

    20:{'A': (468, 598, 35, 35), 'B': (507, 598, 35, 35), 'C': (546, 598, 35, 35), 'D': (585, 598, 35, 35), 'E': (624, 598, 35, 35)},

}



bubble_positions_10 = {

    1: {'A': (274, 68, 35, 35), 'B': (312, 68, 35, 35), 'C': (352, 68, 35, 35), 'D': (392, 68, 35, 35),},

    2: {'A': (274, 126, 35, 35), 'B': (312, 126, 35, 35), 'C': (352, 126, 35, 35), 'D': (392, 126, 35, 35), },

    3: {'A': (274, 185, 35, 35), 'B': (312, 185, 35, 35), 'C': (352, 185, 35, 35), 'D': (392, 185, 35, 35), },

    4: {'A': (274, 243, 35, 35), 'B': (312, 243, 35, 35), 'C': (352, 243, 35, 35), 'D': (392, 243, 35, 35), },

    5: {'A': (274, 302, 35, 35), 'B': (312, 302, 35, 35), 'C': (352, 302, 35, 35), 'D': (392, 302, 35, 35), },

    6: {'A': (274, 360, 35, 35), 'B': (312, 360, 35, 35), 'C': (352, 360, 35, 35), 'D': (392, 360, 35, 35), },

    7: {'A': (274, 420, 35, 35), 'B': (312, 420, 35, 35), 'C': (352, 420, 35, 35), 'D': (392, 420, 35, 35), },

    8: {'A': (274, 479, 35, 35), 'B': (312, 479, 35, 35), 'C': (352, 479, 35, 35), 'D': (392, 479, 35, 35), },

    9: {'A': (274, 537, 35, 35), 'B': (312, 537, 35, 35), 'C': (352, 537, 35, 35), 'D': (392, 537, 35, 35), },

    10:{'A': (274, 598, 35, 35), 'B': (312, 598, 35, 35), 'C': (352, 598, 35, 35), 'D': (392, 598, 35, 35), },

}





# Run the function with an image path

img_path = 'imagem_retificada.jpg'

results, img_with_circles = detect_bubbles(img_path, bubble_positions_20)



# Save the image with circles

output_path = 'imagem_com_circulos.jpg'

cv2.imwrite(output_path, img_with_circles)

print(f"Image with circles saved as: {output_path}")



# Print the results

print("\nDetection Results:")

for question, answer in results.items():

    print(f"Question {question}: Option {answer}")