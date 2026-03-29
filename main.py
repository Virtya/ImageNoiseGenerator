import os.path
import ExponentialNoise as expNoise
import RelayNoise as relNoise
import UniformNoise as uniNoise


# Проверка ввода чисел 1, 2, 3 или 0
def checkNumbers4():
    while True:
        myStr = input("--> ")
        if myStr in {"0", "1", "2", "3"}:
            break
        else:
            print("Введено неверное число\n")
    return myStr


# Выбор шума
def chooseNoiseType():
    print("Выберите шум:")
    print("   1. Равномерный шум")
    print("   2. Экспоненциальный шум")
    print("   3. Шум Рэлея")
    print("   0. Выход из программы")

    myStr = checkNumbers4()
    if myStr == "0":
        exit()
    if myStr == "1":
        workWithUniformNoise()
    elif myStr == "2":
        workWithExponentialNoise()
    else:
        workWithRelayNoise()


# Примеры: test1.jpg, -10, 20
#          test2.jpg, 0, 100
# Работа с равномерным шумом
def workWithUniformNoise():
    imgName = input("Введите название изображения (с расширением) --> ")

    while True:
        if os.path.exists(imgName):
            break
        else:
            print("Файл не найден, повторите ввод")
            imgName = input("Введите название изображения (с расширением) --> ")

    a = int(input("Введите начало отрезка a --> "))
    b = int(input("Введите конец отрезка b --> "))
    Uniform = uniNoise.UniformNoise(imgName, a, b)

    histogramName1 = input("Введите название гистограммы для равномерного (неидеального, без расширения) --> ")
    histogramName2 = input("Введите название гистограммы для равномерного (идеального, без расширения) --> ")
    imageName1 = input("Введите название изображения для равномерного (без расширения) --> ")

    Uniform.saveHistogramNoiseImage1(nameHistogram=histogramName1)
    Uniform.saveHistogramNoiseImage2(nameHistogram=histogramName2)
    Uniform.saveNoiseImage(imageName=imageName1)

    Uniform.density('UniformDensity')
    Uniform.showNoisesHistogram('UniformNoiseHistogram', 50)
    chooseNoiseType()


# Работа с экспоненциальным шумом
def workWithExponentialNoise():
    imgName = input("Введите название изображения (с расширением) --> ")

    while True:
        if os.path.exists(imgName):
            break
        else:
            print("Файл не найден, повторите ввод")
            imgName = input("Введите название изображения (с расширением) --> ")

    a = int(input("Введите a > 0 --> "))
    while True:
        if a > 0:
            break
        a = int(input("Введите a > 0 --> "))

    Exponent = expNoise.ExponentialNoise(imgName, a)

    histogramName = input("Введите название гистограммы для экспоненциального (без расширения) --> ")
    NameImg = input("Введите название изображения для экспоненциального (без расширения) --> ")

    Exponent.saveHistogramNoiseImage(nameHistogram=histogramName)
    Exponent.saveNoiseImage(imageName=NameImg)
    Exponent.density('ExponentialDensity')
    Exponent.showNoisesHistogram('ExponentialNoiseHistogram', 50)

    chooseNoiseType()


# Работа с шумом Релэя
def workWithRelayNoise():
    imgName = input("Введите название изображения (с расширением) --> ")

    while True:
        if os.path.exists(imgName):
            break
        else:
            print("Файл не найден, повторите ввод")
            imgName = input("Введите название изображения (с расширением) --> ")

    mu = float(input("Введите mu > 0 --> "))  # mu желательно > 10, также sigma <= 3 * mu
    while True:
        if mu > 0:
            break
        mu = float(input("Введите mu > 0 --> "))

    sigma = float(input("Введите sigma > 0 --> "))
    while True:
        if sigma > 0:
            break
        sigma = float(input("Введите sigma > 0 --> "))

    Relay = relNoise.RelayNoise(imgName, mu, sigma)

    histogramName = input("Введите название гистограммы для Рэлея (без расширения) --> ")
    imageName = input("Введите название изображения для Рэлея (без расширения) --> ")

    Relay.saveHistogramNoiseImage(nameHistogram=histogramName)
    Relay.saveHistogramOldImage(nameHistogram='OldHistogramRelay')
    Relay.saveNoiseImage(imageName=imageName)
    Relay.showNoisesHistogram('RelayNoiseHistogram', 50)
    chooseNoiseType()


chooseNoiseType()
