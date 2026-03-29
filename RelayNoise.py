import random
import matplotlib.pyplot as plt
import numpy
from PIL import Image
import math
import ImageNoise as imgNoise
from numpy import random


# Центральная предельная теорема
def centralLimitTheorem(mu, sigma, n=12):
    superSum = 0
    i = 0
    mathematicalExpectation = 0
    while i <= n:
        p = random.uniform(0, 1)
        superSum += p
        i += 1
        mathematicalExpectation += 0.5
    return (superSum - mathematicalExpectation) * sigma + mu


# Функция для генерации Рэлеевской величины
def Relay(me, sigma):
    x = centralLimitTheorem(mu=0, sigma=sigma, n=12)
    y = centralLimitTheorem(mu=0, sigma=sigma, n=12)
    return me * math.sqrt(x ** 2 + y ** 2)


# Создание данных для гистограммы
def createDataForHistogram(numpyArray):
    histogram = []
    for string in numpyArray:
        for column in string:
            histogram.append(imgNoise.pixelsBrightness(column))  # добавляем в список яркость каждого пикселя
    imgNoise.deleteZeroAnd255(histogram)
    return histogram


class RelayNoise(imgNoise.ImageNoise):
    def __init__(self, imageName: Image, me: float, sigma: float):
        super().__init__(imageName)  # Генерация родительских конструкторов
        self.sigma = sigma
        self.me = me
        self.createNoiseImageArr()  # Создание массива пикселей зашумленного изображения

    # Плотность
    def density(self, name):
        args = numpy.linspace(0, 200, 100)
        values = [Relay(self.me, self.sigma) for _ in args]
        plt.plot(args, values)
        plt.savefig(name + '.jpg')
        plt.close()

    # Применение зашумленности к пикселю
    def noisePixel(self, pixel):
        randomRGB = Relay(self.me, self.sigma)
        self.noisesList.append(randomRGB)
        return numpy.clip(randomRGB + pixel, 0, 255).astype(numpy.uint8)
