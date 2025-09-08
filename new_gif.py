import imageio.v3 as iio 

filenames = ['Toast21.jpg', 'Toast22.jpg', 'Toast23.jpg','Toast24.jpg','Toast25.jpg']
images = [ ]
for filename in filenames:
    images.append(iio.imread(filename))

from PIL import Image 
import numpy as np 

target_size = images[0].shape[:2]
images_resized = []
for img in images: 
    pil_img = Image.fromarray(img)
    pil_img = pil_img.resize((target_size[1], target_size[0]))
    images_resized.append(np.array(pil_img))

iio.imwrite('New_Toast.gif', images_resized, duration = 500, loop = 0)