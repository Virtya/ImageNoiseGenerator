import matplotlib.pyplot as plt
import numpy
from PIL import Image
import random
import ImageNoise as imgNoise


# Реализация равномерного распределения
def uniform(a, b):
    return 1 / (b - a)


def createDataForHistogram(numpyArray):
    histogram = []
    for string in numpyArray:
        for column in string:
            histogram.append(imgNoise.pixelsBrightness(column))  # Добавляем в список яркость каждого пикселя
    imgNoise.deleteZeroAnd255(histogram)
    return histogram


class UniformNoise(imgNoise.ImageNoise):
    def __init__(self, imageName: Image, a: int = 30, b: int = 50):
        super().__init__(imageName)
        self.a = a
        self.b = b
        self.createNoiseImageArr1()  # Создание массива пикселей зашумленного изображения
        self.createNoiseImageArr2()

    def density(self, name):
        args = numpy.linspace(self.a, self.b, 100)
        values = [uniform(self.a, self.b) for _ in args]
        plt.plot(args, values)
        plt.savefig(name + '.jpg')
        plt.close()

    def noisePixel1(self, pixel):  # Применяет зашумленность к пикселю
        randomRGB = uniform(self.a, self.b)
        self.noisesList.append(randomRGB)
        return numpy.clip(randomRGB + pixel, 0, 255).astype(numpy.uint8)

    def noisePixel2(self, pixel):  # Применяет зашумленность к пикселю
        randomRGB = random.uniform(self.a, self.b)
        self.noisesList.append(randomRGB)
        return numpy.clip(randomRGB + pixel, 0, 255).astype(numpy.uint8)
