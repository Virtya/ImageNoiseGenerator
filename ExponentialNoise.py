import matplotlib.pyplot as plt
from PIL import Image
import ImageNoise as imgNoise
import math
import numpy
import scipy


def exponent(a):
    y = numpy.random.uniform(0, 0.9999)
    x = (math.log(1 - y) / (-a)) * 255
    return x


def createDataForHistogram(numpyArray):
    histogram = []
    for string in numpyArray:
        for column in string:
            histogram.append(imgNoise.pixelsBrightness(column))  # Добавляем в список яркость каждого пикселя
    imgNoise.deleteZeroAnd255(histogram)
    return histogram


class ExponentialNoise(imgNoise.ImageNoise):

    def __init__(self, imageName: Image, a: int):
        super().__init__(imageName)
        self.a = a
        self.createNoiseImageArr()  # Создание массива пикселей зашумленного изображения

    def density(self, name):
        args = numpy.linspace(0, 100, 100)
        values = [scipy.special.expn(self.a, x) for x in args]
        plt.plot(args, values)
        plt.savefig(name + '.jpg')
        plt.close()

    # Применение зашумленности к пикселю
    def noisePixel(self, pixel):
        randomRGB = exponent(self.a)
        self.noisesList.append(randomRGB)
        return numpy.clip(randomRGB + pixel, 0, 255).astype(numpy.uint8)
