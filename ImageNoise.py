import matplotlib.pyplot
import matplotlib.pyplot as plt
import numpy
from PIL import Image
import matplotlib.pyplot as mp


# Удаление нулевых и 255-х пикселей
def deleteZeroAnd255(noisesList):
    i = 0
    while i < len(noisesList):
        while (i < len(noisesList)) and (noisesList[i] == 0 or noisesList[i] >= 255):
            noisesList.pop(i)

        i += 1


# Возвращение яркости пикселя
def pixelsBrightness(pixel) -> int:
    return pixel


def createDataForHistogram(numpyArray):
    histogram = []
    for string in numpyArray:
        for column in string:
            histogram.append(pixelsBrightness(column))  # добавляем в список яркость каждого пиксела
    deleteZeroAnd255(histogram)
    return histogram


class ImageNoise:

    def __init__(self, imageName: str):
        self.imageName = imageName  # Сохранение названия изображения
        self.imageArray = numpy.asarray(Image.open(imageName))  # Изображение -> массив RGB
        self.sizeArray = self.imageArray.shape  # Размерность массива
        self.imageNoiseArray1 = None  # Переменная, которая заполнится массивом пикселей
        self.imageNoiseArray2 = None  # Переменная, которая заполнится массивом пикселей
        self.noisesList = []

    # Сохранение зашумленного изображения
    def saveNoiseImage(self, imageName: str = 'Image Noise'):
        return Image.fromarray(self.imageNoiseArray2).save(imageName + '.jpg')

    # Сохранение гистограммы изображения
    def saveHistogramOldImage(self, countOfIntervals: int = 256,
                              nameHistogram: str = 'histogram old image'):
        data = createDataForHistogram(self.imageArray)
        matplotlib.pyplot.hist(data, bins=countOfIntervals)
        mp.savefig(nameHistogram + '.jpg')
        mp.close()

    # Сохранение гистограммы зашумленного изображения
    def saveHistogramNoiseImage1(self, countOfIntervals=256,
                                 nameHistogram: str = 'histogram noises image'):  # гистограмма обработанного
        # изображения
        data = createDataForHistogram(self.imageNoiseArray1)
        matplotlib.pyplot.hist(data, bins=countOfIntervals)
        mp.savefig(nameHistogram + '.jpg')
        mp.close()

    def saveHistogramNoiseImage2(self, countOfIntervals=256,
                                 nameHistogram: str = 'histogram noises image'):  # гистограмма обработанного
        # изображения
        data = createDataForHistogram(self.imageNoiseArray2)
        matplotlib.pyplot.hist(data, bins=countOfIntervals)
        mp.savefig(nameHistogram + '.jpg')
        mp.close()

    # Зашумление изображения
    def createNoiseImageArr1(self):
        self.imageNoiseArray1 = numpy.zeros(self.imageArray.shape, numpy.uint8)
        for i in range(len(self.imageArray)):
            for j in range(len(self.imageArray[0])):
                self.imageNoiseArray1[i][j] = self.noisePixel1(self.imageArray[i][j])

    def createNoiseImageArr2(self):
        self.imageNoiseArray2 = numpy.zeros(self.imageArray.shape, numpy.uint8)
        for i in range(len(self.imageArray)):
            for j in range(len(self.imageArray[0])):
                self.imageNoiseArray2[i][j] = self.noisePixel2(self.imageArray[i][j])

    # Сохранение гистограммы шума
    def showNoisesHistogram(self, nameHistogram: str, countOfColumns: int = 100):
        plt.hist(self.noisesList, bins=countOfColumns)
        plt.savefig(nameHistogram + '.jpg')
        plt.close()
