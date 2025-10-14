import imageio.v3 as iio

filenames = ['gato2/Cat1.png', 'gato2/Cat2.png', 'gato2/Cat3.png', 'gato2/Cat4.png', 'gato2/Cat5.png', 'gato2/Cat6.png']
images = []

for filename in filenames:
    images.append(iio.imread(filename))

iio.imwrite('judging_cat.gif', images, duration = 500, loop = 0)